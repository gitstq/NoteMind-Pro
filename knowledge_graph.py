"""
NoteMind-Pro - 知识图谱模块
基于笔记内容自动建立关联，构建知识图谱，支持图谱数据存储和关系查询。
"""

import json
from collections import defaultdict
from storage import Storage
from knowledge_engine import KnowledgeEngine
from config import Config


class KnowledgeGraph:
    """知识图谱管理器"""

    def __init__(self, storage=None, engine=None):
        """
        初始化知识图谱
        :param storage: Storage实例
        :param engine: KnowledgeEngine实例
        """
        self.storage = storage or Storage()
        self.engine = engine or KnowledgeEngine(self.storage)
        self.similarity_threshold = Config.get("graph_similarity_threshold", 0.3)
        self.max_nodes = Config.get("graph_max_nodes", 50)

    # ==================== 图谱构建 ====================

    def build_graph(self, note_ids=None):
        """
        构建知识图谱
        :param note_ids: 指定笔记ID列表，None表示处理所有笔记
        :return: 构建统计信息
        """
        try:
            # 获取需要处理的笔记
            if note_ids:
                notes = []
                for nid in note_ids:
                    note = self.storage.query_one(
                        "SELECT id, title, content FROM notes WHERE id = ? AND is_deleted = 0",
                        (nid,)
                    )
                    if note:
                        notes.append(note)
            else:
                notes = self.storage.query(
                    "SELECT id, title, content FROM notes WHERE is_deleted = 0 LIMIT ?",
                    (self.max_nodes,)
                )

            if len(notes) < 2:
                return {"nodes_added": 0, "edges_added": 0, "message": "笔记数量不足，无法构建图谱"}

            # 清除旧的图谱数据
            self.storage.execute("DELETE FROM graph_edges")
            self.storage.execute("DELETE FROM graph_nodes")

            # 创建节点
            node_map = {}  # note_id -> graph_node_id
            for note in notes:
                cursor = self.storage.execute(
                    "INSERT INTO graph_nodes (note_id, label, weight) VALUES (?, ?, ?)",
                    (note["id"], note["title"][:50], 1.0)
                )
                node_map[note["id"]] = cursor.lastrowid

            # 计算相似度并创建边
            edges_added = 0
            for i, note_a in enumerate(notes):
                similar = self.engine.find_similar_notes(note_a["id"], limit=len(notes))
                for sim in similar:
                    if sim["note_id"] in node_map and sim["score"] >= self.similarity_threshold:
                        source_id = node_map[note_a["id"]]
                        target_id = node_map[sim["note_id"]]
                        # 避免重复边
                        existing = self.storage.query_one(
                            "SELECT id FROM graph_edges WHERE source_id = ? AND target_id = ?",
                            (source_id, target_id)
                        )
                        if not existing:
                            self.storage.execute(
                                "INSERT INTO graph_edges (source_id, target_id, weight, relation_type) VALUES (?, ?, ?, ?)",
                                (source_id, target_id, sim["score"], "similar")
                            )
                            edges_added += 1

            return {
                "nodes_added": len(node_map),
                "edges_added": edges_added,
                "message": f"图谱构建完成：{len(node_map)}个节点，{edges_added}条边",
            }
        except Exception as e:
            raise RuntimeError(f"构建知识图谱失败: {e}")

    def update_graph_for_note(self, note_id):
        """
        更新单个笔记在图谱中的位置
        :param note_id: 笔记ID
        """
        try:
            note = self.storage.query_one(
                "SELECT id, title, content FROM notes WHERE id = ? AND is_deleted = 0",
                (note_id,)
            )
            if not note:
                return

            # 检查节点是否已存在
            existing_node = self.storage.query_one(
                "SELECT id FROM graph_nodes WHERE note_id = ?",
                (note_id,)
            )

            if not existing_node:
                # 创建新节点
                self.storage.execute(
                    "INSERT INTO graph_nodes (note_id, label, weight) VALUES (?, ?, ?)",
                    (note_id, note["title"][:50], 1.0)
                )
                node_id = self.storage.query_one(
                    "SELECT id FROM graph_nodes WHERE note_id = ?",
                    (note_id,)
                )["id"]
            else:
                node_id = existing_node["id"]
                # 更新标签
                self.storage.execute(
                    "UPDATE graph_nodes SET label = ? WHERE id = ?",
                    (note["title"][:50], node_id)
                )

            # 查找相似笔记并创建/更新边
            similar = self.engine.find_similar_notes(note_id, limit=20)
            for sim in similar:
                if sim["score"] >= self.similarity_threshold:
                    target_node = self.storage.query_one(
                        "SELECT id FROM graph_nodes WHERE note_id = ?",
                        (sim["note_id"],)
                    )
                    if target_node:
                        # 更新或创建边
                        self.storage.execute(
                            """INSERT INTO graph_edges (source_id, target_id, weight, relation_type)
                               VALUES (?, ?, ?, ?)
                               ON CONFLICT(source_id, target_id) DO UPDATE SET weight = ?""",
                            (node_id, target_node["id"], sim["score"], "similar", sim["score"])
                        )
        except Exception as e:
            raise RuntimeError(f"更新图谱节点失败: {e}")

    def remove_note_from_graph(self, note_id):
        """
        从图谱中移除笔记节点
        :param note_id: 笔记ID
        """
        try:
            node = self.storage.query_one(
                "SELECT id FROM graph_nodes WHERE note_id = ?",
                (note_id,)
            )
            if node:
                self.storage.execute("DELETE FROM graph_edges WHERE source_id = ? OR target_id = ?", (node["id"], node["id"]))
                self.storage.execute("DELETE FROM graph_nodes WHERE note_id = ?", (note_id,))
        except Exception as e:
            raise RuntimeError(f"从图谱移除节点失败: {e}")

    # ==================== 图谱查询 ====================

    def get_graph_data(self):
        """
        获取完整的图谱数据（用于可视化）
        :return: 图谱数据字典，包含nodes和edges
        """
        try:
            nodes = self.storage.query("SELECT * FROM graph_nodes")
            edges = self.storage.query("SELECT * FROM graph_edges")

            # 构建节点数据
            graph_nodes = []
            for node in nodes:
                note = self.storage.query_one(
                    "SELECT title, word_count FROM notes WHERE id = ?",
                    (node["note_id"],)
                )
                graph_nodes.append({
                    "id": node["id"],
                    "note_id": node["note_id"],
                    "label": node["label"],
                    "title": note["title"] if note else node["label"],
                    "weight": node["weight"],
                    "size": max(10, min(40, (note["word_count"] if note else 100) / 10 + 10)),
                })

            # 构建边数据
            graph_edges = []
            for edge in edges:
                graph_edges.append({
                    "source": edge["source_id"],
                    "target": edge["target_id"],
                    "weight": edge["weight"],
                    "relation_type": edge["relation_type"],
                })

            return {
                "nodes": graph_nodes,
                "edges": graph_edges,
                "stats": {
                    "node_count": len(graph_nodes),
                    "edge_count": len(graph_edges),
                }
            }
        except Exception as e:
            raise RuntimeError(f"获取图谱数据失败: {e}")

    def get_node_connections(self, note_id):
        """
        获取指定笔记的关联节点
        :param note_id: 笔记ID
        :return: 关联节点列表
        """
        try:
            node = self.storage.query_one(
                "SELECT id FROM graph_nodes WHERE note_id = ?",
                (note_id,)
            )
            if not node:
                return []

            node_id = node["id"]

            # 获取所有连接的边
            edges = self.storage.query(
                "SELECT * FROM graph_edges WHERE source_id = ? OR target_id = ?",
                (node_id, node_id)
            )

            connected_node_ids = set()
            for edge in edges:
                if edge["source_id"] == node_id:
                    connected_node_ids.add(edge["target_id"])
                else:
                    connected_node_ids.add(edge["source_id"])

            # 获取连接节点的详细信息
            connections = []
            for cn_id in connected_node_ids:
                cn = self.storage.query_one("SELECT * FROM graph_nodes WHERE id = ?", (cn_id,))
                if cn:
                    # 获取边的权重
                    edge = self.storage.query_one(
                        "SELECT weight FROM graph_edges WHERE (source_id = ? AND target_id = ?) OR (source_id = ? AND target_id = ?)",
                        (node_id, cn_id, cn_id, node_id)
                    )
                    connections.append({
                        "note_id": cn["note_id"],
                        "label": cn["label"],
                        "weight": edge["weight"] if edge else 0,
                    })

            connections.sort(key=lambda x: x["weight"], reverse=True)
            return connections
        except Exception as e:
            raise RuntimeError(f"获取节点关联失败: {e}")

    def get_graph_stats(self):
        """
        获取图谱统计信息
        :return: 统计信息字典
        """
        try:
            node_count = self.storage.query_one("SELECT COUNT(*) as count FROM graph_nodes")["count"]
            edge_count = self.storage.query_one("SELECT COUNT(*) as count FROM graph_edges")["count"]

            # 计算平均连接数
            avg_connections = 0
            if node_count > 0:
                avg_connections = round(edge_count * 2 / node_count, 2)

            # 找出连接最多的节点
            hub_nodes = self.storage.query("""
                SELECT gn.note_id, gn.label,
                       (SELECT COUNT(*) FROM graph_edges WHERE source_id = gn.id OR target_id = gn.id) as connections
                FROM graph_nodes gn
                ORDER BY connections DESC
                LIMIT 5
            """)

            return {
                "node_count": node_count,
                "edge_count": edge_count,
                "avg_connections": avg_connections,
                "hub_nodes": hub_nodes,
            }
        except Exception as e:
            raise RuntimeError(f"获取图谱统计失败: {e}")

    def find_path(self, source_note_id, target_note_id):
        """
        查找两个笔记之间的路径（BFS）
        :param source_note_id: 起始笔记ID
        :param target_note_id: 目标笔记ID
        :return: 路径节点列表
        """
        try:
            source_node = self.storage.query_one(
                "SELECT id FROM graph_nodes WHERE note_id = ?",
                (source_note_id,)
            )
            target_node = self.storage.query_one(
                "SELECT id FROM graph_nodes WHERE note_id = ?",
                (target_note_id,)
            )

            if not source_node or not target_node:
                return None

            if source_node["id"] == target_node["id"]:
                return [source_note_id]

            # BFS搜索
            from collections import deque
            queue = deque([(source_node["id"], [source_node["id"]])])
            visited = {source_node["id"]}

            while queue:
                current_id, path = queue.popleft()

                # 获取邻居
                neighbors = self.storage.query(
                    "SELECT source_id, target_id FROM graph_edges WHERE source_id = ? OR target_id = ?",
                    (current_id, current_id)
                )

                for edge in neighbors:
                    neighbor_id = edge["target_id"] if edge["source_id"] == current_id else edge["source_id"]
                    if neighbor_id == target_node["id"]:
                        # 找到路径，转换为note_id
                        node_path = path + [neighbor_id]
                        note_path = []
                        for nid in node_path:
                            node = self.storage.query_one("SELECT note_id FROM graph_nodes WHERE id = ?", (nid,))
                            if node:
                                note_path.append(node["note_id"])
                        return note_path

                    if neighbor_id not in visited:
                        visited.add(neighbor_id)
                        queue.append((neighbor_id, path + [neighbor_id]))

            return None  # 无路径
        except Exception as e:
            raise RuntimeError(f"查找路径失败: {e}")

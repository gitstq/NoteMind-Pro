"""
NoteMind-Pro - 笔记管理模块
提供笔记的创建、编辑、删除、搜索、标签管理、文件夹管理等功能。
"""

import re
import time
from datetime import datetime
from storage import Storage


class NoteManager:
    """笔记管理器"""

    def __init__(self, storage=None):
        """
        初始化笔记管理器
        :param storage: Storage实例，默认创建新实例
        """
        self.storage = storage or Storage()

    # ==================== 笔记 CRUD ====================

    def create_note(self, title, content="", folder_id=None, tags=None):
        """
        创建笔记
        :param title: 笔记标题
        :param content: 笔记内容（支持Markdown）
        :param folder_id: 所属文件夹ID
        :param tags: 标签列表
        :return: 创建的笔记字典
        """
        if not title or not title.strip():
            raise ValueError("笔记标题不能为空")

        title = title.strip()
        content = content or ""
        word_count = len(content)

        try:
            cursor = self.storage.execute(
                """INSERT INTO notes (title, content, folder_id, word_count)
                   VALUES (?, ?, ?, ?)""",
                (title, content, folder_id, word_count)
            )
            note_id = cursor.lastrowid

            # 处理标签
            if tags:
                self._set_note_tags(note_id, tags)

            note = self.get_note(note_id)
            return note
        except Exception as e:
            raise RuntimeError(f"创建笔记失败: {e}")

    def get_note(self, note_id):
        """
        获取单个笔记
        :param note_id: 笔记ID
        :return: 笔记字典，包含标签信息
        """
        note = self.storage.query_one(
            "SELECT * FROM notes WHERE id = ? AND is_deleted = 0",
            (note_id,)
        )
        if note:
            note["tags"] = self._get_note_tags(note_id)
            # 获取文件夹名称
            if note.get("folder_id"):
                folder = self.storage.query_one(
                    "SELECT name FROM folders WHERE id = ?",
                    (note["folder_id"],)
                )
                note["folder_name"] = folder["name"] if folder else None
            else:
                note["folder_name"] = None
        return note

    def update_note(self, note_id, title=None, content=None, folder_id=None, tags=None):
        """
        更新笔记
        :param note_id: 笔记ID
        :param title: 新标题（None表示不更新）
        :param content: 新内容（None表示不更新）
        :param folder_id: 新文件夹ID（None表示不更新）
        :param tags: 新标签列表（None表示不更新）
        :return: 更新后的笔记字典
        """
        note = self.get_note(note_id)
        if not note:
            raise ValueError(f"笔记ID {note_id} 不存在")

        try:
            updates = []
            params = []

            if title is not None:
                if not title.strip():
                    raise ValueError("笔记标题不能为空")
                updates.append("title = ?")
                params.append(title.strip())

            if content is not None:
                updates.append("content = ?")
                params.append(content)
                updates.append("word_count = ?")
                params.append(len(content))

            if folder_id is not None:
                updates.append("folder_id = ?")
                params.append(folder_id)

            if updates:
                updates.append("updated_at = CURRENT_TIMESTAMP")
                params.append(note_id)
                sql = f"UPDATE notes SET {', '.join(updates)} WHERE id = ?"
                self.storage.execute(sql, params)

            # 更新标签
            if tags is not None:
                self._set_note_tags(note_id, tags)

            return self.get_note(note_id)
        except Exception as e:
            raise RuntimeError(f"更新笔记失败: {e}")

    def delete_note(self, note_id):
        """
        删除笔记（软删除）
        :param note_id: 笔记ID
        :return: 是否成功
        """
        note = self.get_note(note_id)
        if not note:
            raise ValueError(f"笔记ID {note_id} 不存在")

        try:
            self.storage.execute(
                "UPDATE notes SET is_deleted = 1, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                (note_id,)
            )
            return True
        except Exception as e:
            raise RuntimeError(f"删除笔记失败: {e}")

    def permanent_delete_note(self, note_id):
        """
        永久删除笔记
        :param note_id: 笔记ID
        """
        try:
            self.storage.execute("DELETE FROM note_tags WHERE note_id = ?", (note_id,))
            self.storage.execute("DELETE FROM graph_nodes WHERE note_id = ?", (note_id,))
            self.storage.execute("DELETE FROM search_index WHERE note_id = ?", (note_id,))
            self.storage.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        except Exception as e:
            raise RuntimeError(f"永久删除笔记失败: {e}")

    # ==================== 笔记列表与搜索 ====================

    def list_notes(self, folder_id=None, tag=None, limit=50, offset=0, sort_by="updated_at", order="desc"):
        """
        获取笔记列表
        :param folder_id: 按文件夹筛选
        :param tag: 按标签筛选
        :param limit: 返回数量限制
        :param offset: 偏移量
        :param sort_by: 排序字段
        :param order: 排序方向 asc/desc
        :return: 笔记列表
        """
        try:
            conditions = ["is_deleted = 0"]
            params = []

            if folder_id is not None:
                conditions.append("folder_id = ?")
                params.append(folder_id)

            if tag:
                conditions.append("""
                    id IN (SELECT note_id FROM note_tags
                           WHERE tag_id IN (SELECT id FROM tags WHERE name = ?))
                """)
                params.append(tag)

            # 验证排序字段
            allowed_sort = ["created_at", "updated_at", "title", "word_count"]
            if sort_by not in allowed_sort:
                sort_by = "updated_at"
            if order.lower() not in ("asc", "desc"):
                order = "desc"

            where = " AND ".join(conditions)
            sql = f"SELECT * FROM notes WHERE {where} ORDER BY {sort_by} {order.upper()} LIMIT ? OFFSET ?"
            params.extend([limit, offset])

            notes = self.storage.query(sql, params)
            # 为每个笔记附加标签
            for note in notes:
                note["tags"] = self._get_note_tags(note["id"])

            return notes
        except Exception as e:
            raise RuntimeError(f"获取笔记列表失败: {e}")

    def search_notes(self, keyword, limit=20):
        """
        搜索笔记（标题和内容）
        :param keyword: 搜索关键词
        :param limit: 返回数量限制
        :return: 匹配的笔记列表
        """
        if not keyword or not keyword.strip():
            return []

        try:
            keyword = f"%{keyword.strip()}%"
            notes = self.storage.query(
                """SELECT * FROM notes WHERE is_deleted = 0
                   AND (title LIKE ? OR content LIKE ?)
                   ORDER BY updated_at DESC LIMIT ?""",
                (keyword, keyword, limit)
            )
            for note in notes:
                note["tags"] = self._get_note_tags(note["id"])
            return notes
        except Exception as e:
            raise RuntimeError(f"搜索笔记失败: {e}")

    def get_all_notes(self, include_deleted=False):
        """
        获取所有笔记
        :param include_deleted: 是否包含已删除的笔记
        :return: 所有笔记列表
        """
        try:
            if include_deleted:
                notes = self.storage.query("SELECT * FROM notes ORDER BY updated_at DESC")
            else:
                notes = self.storage.query("SELECT * FROM notes WHERE is_deleted = 0 ORDER BY updated_at DESC")
            for note in notes:
                note["tags"] = self._get_note_tags(note["id"])
            return notes
        except Exception as e:
            raise RuntimeError(f"获取所有笔记失败: {e}")

    # ==================== 标签管理 ====================

    def _get_note_tags(self, note_id):
        """获取笔记的标签列表"""
        try:
            rows = self.storage.query(
                """SELECT t.id, t.name FROM tags t
                   JOIN note_tags nt ON t.id = nt.tag_id
                   WHERE nt.note_id = ?""",
                (note_id,)
            )
            return [row["name"] for row in rows]
        except Exception:
            return []

    def _set_note_tags(self, note_id, tags):
        """
        设置笔记的标签（替换现有标签）
        :param note_id: 笔记ID
        :param tags: 标签名称列表
        """
        try:
            # 先清除现有标签
            self.storage.execute(
                "DELETE FROM note_tags WHERE note_id = ?",
                (note_id,)
            )
            # 添加新标签
            for tag_name in tags:
                tag_name = tag_name.strip()
                if not tag_name:
                    continue
                # 获取或创建标签
                tag = self.storage.query_one("SELECT id FROM tags WHERE name = ?", (tag_name,))
                if not tag:
                    cursor = self.storage.execute(
                        "INSERT INTO tags (name) VALUES (?)",
                        (tag_name,)
                    )
                    tag_id = cursor.lastrowid
                else:
                    tag_id = tag["id"]
                # 关联笔记和标签
                self.storage.execute(
                    "INSERT OR IGNORE INTO note_tags (note_id, tag_id) VALUES (?, ?)",
                    (note_id, tag_id)
                )
        except Exception as e:
            raise RuntimeError(f"设置笔记标签失败: {e}")

    def add_tag_to_note(self, note_id, tag_name):
        """为笔记添加单个标签"""
        note = self.get_note(note_id)
        if not note:
            raise ValueError(f"笔记ID {note_id} 不存在")
        tags = note["tags"]
        if tag_name.strip() not in tags:
            tags.append(tag_name.strip())
            self._set_note_tags(note_id, tags)

    def remove_tag_from_note(self, note_id, tag_name):
        """从笔记移除单个标签"""
        note = self.get_note(note_id)
        if not note:
            raise ValueError(f"笔记ID {note_id} 不存在")
        tags = [t for t in note["tags"] if t != tag_name.strip()]
        self._set_note_tags(note_id, tags)

    def list_all_tags(self):
        """获取所有标签及其使用次数"""
        try:
            tags = self.storage.query(
                """SELECT t.id, t.name, COUNT(nt.note_id) as note_count
                   FROM tags t
                   LEFT JOIN note_tags nt ON t.id = nt.tag_id
                   GROUP BY t.id
                   ORDER BY note_count DESC"""
            )
            return tags
        except Exception as e:
            raise RuntimeError(f"获取标签列表失败: {e}")

    # ==================== 文件夹管理 ====================

    def create_folder(self, name, parent_id=None):
        """
        创建文件夹
        :param name: 文件夹名称
        :param parent_id: 父文件夹ID
        :return: 文件夹字典
        """
        if not name or not name.strip():
            raise ValueError("文件夹名称不能为空")

        try:
            cursor = self.storage.execute(
                "INSERT INTO folders (name, parent_id) VALUES (?, ?)",
                (name.strip(), parent_id)
            )
            folder_id = cursor.lastrowid
            return self.storage.query_one("SELECT * FROM folders WHERE id = ?", (folder_id,))
        except Exception as e:
            if "UNIQUE" in str(e):
                raise ValueError(f"文件夹 '{name}' 已存在")
            raise RuntimeError(f"创建文件夹失败: {e}")

    def get_folder(self, folder_id):
        """获取文件夹信息"""
        return self.storage.query_one("SELECT * FROM folders WHERE id = ?", (folder_id,))

    def update_folder(self, folder_id, name=None, parent_id=None):
        """更新文件夹"""
        folder = self.get_folder(folder_id)
        if not folder:
            raise ValueError(f"文件夹ID {folder_id} 不存在")

        updates = []
        params = []
        if name is not None:
            if not name.strip():
                raise ValueError("文件夹名称不能为空")
            updates.append("name = ?")
            params.append(name.strip())
        if parent_id is not None:
            updates.append("parent_id = ?")
            params.append(parent_id)

        if updates:
            params.append(folder_id)
            sql = f"UPDATE folders SET {', '.join(updates)} WHERE id = ?"
            self.storage.execute(sql, params)

        return self.get_folder(folder_id)

    def delete_folder(self, folder_id):
        """
        删除文件夹（将其下的笔记移至无文件夹状态）
        :param folder_id: 文件夹ID
        """
        folder = self.get_folder(folder_id)
        if not folder:
            raise ValueError(f"文件夹ID {folder_id} 不存在")

        try:
            # 将该文件夹下的笔记移至无文件夹
            self.storage.execute(
                "UPDATE notes SET folder_id = NULL WHERE folder_id = ?",
                (folder_id,)
            )
            # 删除子文件夹的父级引用
            self.storage.execute(
                "UPDATE folders SET parent_id = NULL WHERE parent_id = ?",
                (folder_id,)
            )
            # 删除文件夹
            self.storage.execute("DELETE FROM folders WHERE id = ?", (folder_id,))
            return True
        except Exception as e:
            raise RuntimeError(f"删除文件夹失败: {e}")

    def list_folders(self):
        """获取所有文件夹"""
        try:
            folders = self.storage.query("SELECT * FROM folders ORDER BY name")
            # 为每个文件夹统计笔记数量
            for folder in folders:
                count = self.storage.query_one(
                    "SELECT COUNT(*) as count FROM notes WHERE folder_id = ? AND is_deleted = 0",
                    (folder["id"],)
                )
                folder["note_count"] = count["count"]
            return folders
        except Exception as e:
            raise RuntimeError(f"获取文件夹列表失败: {e}")

    def get_folder_tree(self):
        """
        获取文件夹树形结构
        :return: 树形结构列表
        """
        folders = self.list_folders()
        folder_map = {f["id"]: {**f, "children": []} for f in folders}
        tree = []

        for folder in folders.values():
            parent_id = folder.get("parent_id")
            if parent_id and parent_id in folder_map:
                folder_map[parent_id]["children"].append(folder)
            else:
                tree.append(folder)

        return tree

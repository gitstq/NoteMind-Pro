"""
NoteMind-Pro - 数据存储模块
基于SQLite实现笔记、标签、文件夹、知识图谱等数据的持久化存储。
"""

import sqlite3
import os
import json
import shutil
import time
from datetime import datetime
from config import Config


class Storage:
    """SQLite数据存储管理器"""

    def __init__(self, db_path=None):
        """
        初始化数据库连接
        :param db_path: 数据库文件路径，默认从配置读取
        """
        if db_path is None:
            db_path = Config.get_db_path()

        self.db_path = db_path
        # 确保数据库目录存在
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.conn = None
        self._connect()
        self._init_tables()

    def _connect(self):
        """建立数据库连接"""
        try:
            self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
            self.conn.row_factory = sqlite3.Row
            self.conn.execute("PRAGMA journal_mode=WAL")
            self.conn.execute("PRAGMA foreign_keys=ON")
        except sqlite3.Error as e:
            raise RuntimeError(f"数据库连接失败: {e}")

    def _init_tables(self):
        """初始化数据库表结构"""
        try:
            cursor = self.conn.cursor()

            # 笔记表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL DEFAULT '',
                    folder_id INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_deleted INTEGER DEFAULT 0,
                    word_count INTEGER DEFAULT 0
                )
            """)

            # 文件夹表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS folders (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    parent_id INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (parent_id) REFERENCES folders(id) ON DELETE SET NULL
                )
            """)

            # 标签表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tags (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # 笔记-标签关联表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS note_tags (
                    note_id INTEGER NOT NULL,
                    tag_id INTEGER NOT NULL,
                    PRIMARY KEY (note_id, tag_id),
                    FOREIGN KEY (note_id) REFERENCES notes(id) ON DELETE CASCADE,
                    FOREIGN KEY (tag_id) REFERENCES tags(id) ON DELETE CASCADE
                )
            """)

            # 知识图谱 - 节点表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS graph_nodes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    note_id INTEGER NOT NULL UNIQUE,
                    label TEXT NOT NULL,
                    weight REAL DEFAULT 1.0,
                    FOREIGN KEY (note_id) REFERENCES notes(id) ON DELETE CASCADE
                )
            """)

            # 知识图谱 - 边表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS graph_edges (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    source_id INTEGER NOT NULL,
                    target_id INTEGER NOT NULL,
                    weight REAL DEFAULT 1.0,
                    relation_type TEXT DEFAULT 'similar',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (source_id) REFERENCES graph_nodes(id) ON DELETE CASCADE,
                    FOREIGN KEY (target_id) REFERENCES graph_nodes(id) ON DELETE CASCADE,
                    UNIQUE(source_id, target_id)
                )
            """)

            # 搜索索引表（关键词倒排索引）
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS search_index (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    note_id INTEGER NOT NULL,
                    keyword TEXT NOT NULL,
                    tfidf_score REAL DEFAULT 0.0,
                    FOREIGN KEY (note_id) REFERENCES notes(id) ON DELETE CASCADE
                )
            """)

            # 创建索引
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_notes_folder ON notes(folder_id)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_notes_deleted ON notes(is_deleted)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_notes_updated ON notes(updated_at)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_note_tags_note ON note_tags(note_id)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_note_tags_tag ON note_tags(tag_id)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_search_note ON search_index(note_id)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_search_keyword ON search_index(keyword)")

            self.conn.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"数据库表初始化失败: {e}")

    def execute(self, sql, params=None):
        """
        执行SQL语句
        :param sql: SQL语句
        :param params: 参数
        :return: cursor
        """
        try:
            cursor = self.conn.cursor()
            if params:
                cursor.execute(sql, params)
            else:
                cursor.execute(sql)
            self.conn.commit()
            return cursor
        except sqlite3.Error as e:
            self.conn.rollback()
            raise RuntimeError(f"SQL执行失败: {e}\nSQL: {sql}")

    def query(self, sql, params=None):
        """
        查询SQL语句
        :param sql: SQL语句
        :param params: 参数
        :return: 查询结果列表
        """
        try:
            cursor = self.conn.cursor()
            if params:
                cursor.execute(sql, params)
            else:
                cursor.execute(sql)
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
        except sqlite3.Error as e:
            raise RuntimeError(f"SQL查询失败: {e}\nSQL: {sql}")

    def query_one(self, sql, params=None):
        """
        查询单条记录
        :param sql: SQL语句
        :param params: 参数
        :return: 单条记录字典或None
        """
        try:
            cursor = self.conn.cursor()
            if params:
                cursor.execute(sql, params)
            else:
                cursor.execute(sql)
            row = cursor.fetchone()
            return dict(row) if row else None
        except sqlite3.Error as e:
            raise RuntimeError(f"SQL查询失败: {e}\nSQL: {sql}")

    def backup(self, backup_path=None):
        """
        备份数据库
        :param backup_path: 备份文件路径，默认使用备份目录
        :return: 备份文件路径
        """
        if backup_path is None:
            backup_dir = Config.get_backup_dir()
            os.makedirs(backup_dir, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = os.path.join(backup_dir, f"notemind_backup_{timestamp}.db")

        try:
            # 使用SQLite的备份API
            dest_conn = sqlite3.connect(backup_path)
            self.conn.backup(dest_conn)
            dest_conn.close()
            return backup_path
        except sqlite3.Error as e:
            raise RuntimeError(f"数据库备份失败: {e}")

    def export_json(self, export_path=None):
        """
        导出所有数据为JSON格式
        :param export_path: 导出文件路径
        :return: 导出文件路径
        """
        if export_path is None:
            backup_dir = Config.get_backup_dir()
            os.makedirs(backup_dir, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            export_path = os.path.join(backup_dir, f"notemind_export_{timestamp}.json")

        try:
            data = {
                "export_time": datetime.now().isoformat(),
                "version": Config.get("version"),
                "notes": self.query("SELECT * FROM notes WHERE is_deleted = 0"),
                "folders": self.query("SELECT * FROM folders"),
                "tags": self.query("SELECT * FROM tags"),
                "note_tags": self.query("SELECT * FROM note_tags"),
                "graph_nodes": self.query("SELECT * FROM graph_nodes"),
                "graph_edges": self.query("SELECT * FROM graph_edges"),
            }
            with open(export_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False, default=str)
            return export_path
        except (IOError, sqlite3.Error) as e:
            raise RuntimeError(f"数据导出失败: {e}")

    def import_json(self, import_path):
        """
        从JSON文件导入数据
        :param import_path: 导入文件路径
        """
        try:
            with open(import_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            cursor = self.conn.cursor()

            # 导入文件夹
            if "folders" in data:
                for folder in data["folders"]:
                    cursor.execute(
                        "INSERT OR IGNORE INTO folders (id, name, parent_id, created_at) VALUES (?, ?, ?, ?)",
                        (folder["id"], folder["name"], folder.get("parent_id"), folder.get("created_at"))
                    )

            # 导入笔记
            if "notes" in data:
                for note in data["notes"]:
                    cursor.execute(
                        """INSERT OR REPLACE INTO notes (id, title, content, folder_id, created_at, updated_at, is_deleted, word_count)
                           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                        (note["id"], note["title"], note["content"], note.get("folder_id"),
                         note.get("created_at"), note.get("updated_at"), note.get("is_deleted", 0), note.get("word_count", 0))
                    )

            # 导入标签
            if "tags" in data:
                for tag in data["tags"]:
                    cursor.execute(
                        "INSERT OR IGNORE INTO tags (id, name, created_at) VALUES (?, ?, ?)",
                        (tag["id"], tag["name"], tag.get("created_at"))
                    )

            # 导入笔记-标签关联
            if "note_tags" in data:
                for nt in data["note_tags"]:
                    cursor.execute(
                        "INSERT OR IGNORE INTO note_tags (note_id, tag_id) VALUES (?, ?)",
                        (nt["note_id"], nt["tag_id"])
                    )

            self.conn.commit()
        except (IOError, json.JSONDecodeError, sqlite3.Error) as e:
            self.conn.rollback()
            raise RuntimeError(f"数据导入失败: {e}")

    def get_stats(self):
        """
        获取数据库统计信息
        :return: 统计信息字典
        """
        try:
            note_count = self.query_one("SELECT COUNT(*) as count FROM notes WHERE is_deleted = 0")["count"]
            folder_count = self.query_one("SELECT COUNT(*) as count FROM folders")["count"]
            tag_count = self.query_one("SELECT COUNT(*) as count FROM tags")["count"]
            graph_node_count = self.query_one("SELECT COUNT(*) as count FROM graph_nodes")["count"]
            graph_edge_count = self.query_one("SELECT COUNT(*) as count FROM graph_edges")["count"]
            db_size = os.path.getsize(self.db_path) if os.path.exists(self.db_path) else 0

            return {
                "note_count": note_count,
                "folder_count": folder_count,
                "tag_count": tag_count,
                "graph_node_count": graph_node_count,
                "graph_edge_count": graph_edge_count,
                "db_size": db_size,
                "db_size_human": self._format_size(db_size),
            }
        except sqlite3.Error as e:
            raise RuntimeError(f"获取统计信息失败: {e}")

    @staticmethod
    def _format_size(size_bytes):
        """格式化文件大小"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} TB"

    def close(self):
        """关闭数据库连接"""
        if self.conn:
            self.conn.close()
            self.conn = None

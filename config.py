"""
NoteMind-Pro - 配置管理模块
管理应用的全局配置，包括数据库路径、Web服务器端口等。
"""

import os
import json
import sys

# 默认配置
DEFAULT_CONFIG = {
    "app_name": "NoteMind-Pro",
    "version": "1.0.0",
    # 数据库配置
    "db_path": "data/notemind.db",
    # Web服务器配置
    "web_host": "127.0.0.1",
    "web_port": 8080,
    # 知识引擎配置
    "search_result_limit": 20,
    "tfidf_min_freq": 1,
    "summary_max_length": 200,
    # 知识图谱配置
    "graph_similarity_threshold": 0.3,
    "graph_max_nodes": 50,
    # 备份配置
    "backup_dir": "backups",
    # CLI配置
    "cli_page_size": 10,
}


class Config:
    """全局配置管理器"""

    _instance = None
    _config = None

    def __new__(cls):
        """单例模式"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._config = dict(DEFAULT_CONFIG)
        return cls._instance

    @classmethod
    def load(cls, config_path=None):
        """
        从配置文件加载配置
        :param config_path: 配置文件路径，默认为项目根目录下的 config.json
        """
        instance = cls()
        if config_path is None:
            # 默认配置文件路径：项目根目录下
            config_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")

        if os.path.exists(config_path):
            try:
                with open(config_path, "r", encoding="utf-8") as f:
                    user_config = json.load(f)
                # 合并用户配置到默认配置
                instance._config.update(user_config)
            except (json.JSONDecodeError, IOError) as e:
                print(f"[警告] 加载配置文件失败: {e}，使用默认配置")
        return instance

    @classmethod
    def save(cls, config_path=None):
        """
        保存当前配置到文件
        :param config_path: 配置文件路径
        """
        instance = cls()
        if config_path is None:
            config_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")
        try:
            os.makedirs(os.path.dirname(config_path), exist_ok=True)
            with open(config_path, "w", encoding="utf-8") as f:
                json.dump(instance._config, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"[错误] 保存配置文件失败: {e}")

    @classmethod
    def get(cls, key, default=None):
        """
        获取配置值
        :param key: 配置键
        :param default: 默认值
        """
        instance = cls()
        return instance._config.get(key, default)

    @classmethod
    def set(cls, key, value):
        """
        设置配置值
        :param key: 配置键
        :param value: 配置值
        """
        instance = cls()
        instance._config[key] = value

    @classmethod
    def get_all(cls):
        """获取所有配置"""
        instance = cls()
        return dict(instance._config)

    @classmethod
    def get_db_path(cls):
        """获取数据库绝对路径"""
        db_path = cls.get("db_path")
        if not os.path.isabs(db_path):
            db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), db_path)
        return db_path

    @classmethod
    def get_backup_dir(cls):
        """获取备份目录绝对路径"""
        backup_dir = cls.get("backup_dir")
        if not os.path.isabs(backup_dir):
            backup_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), backup_dir)
        return backup_dir

    @classmethod
    def ensure_dirs(cls):
        """确保必要的目录存在"""
        db_path = cls.get_db_path()
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        backup_dir = cls.get_backup_dir()
        os.makedirs(backup_dir, exist_ok=True)

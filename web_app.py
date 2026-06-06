"""
NoteMind-Pro - Web服务器模块
基于Python内置http.server实现轻量Web服务器，提供REST API和前端界面。
零外部依赖，不使用Flask。
"""

import json
import os
import sys
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime

from storage import Storage
from note_manager import NoteManager
from knowledge_engine import KnowledgeEngine
from knowledge_graph import KnowledgeGraph
from document_importer import DocumentImporter
from config import Config


class NoteMindAPI:
    """REST API处理器"""

    def __init__(self):
        """初始化API"""
        self.storage = Storage()
        self.note_manager = NoteManager(self.storage)
        self.engine = KnowledgeEngine(self.storage)
        self.graph = KnowledgeGraph(self.storage, self.engine)
        self.importer = DocumentImporter(self.note_manager)

    def handle_request(self, method, path, body=None, query_params=None):
        """
        处理API请求
        :param method: HTTP方法
        :param path: 请求路径
        :param body: 请求体
        :param query_params: 查询参数
        :return: (status_code, response_data)
        """
        try:
            # 路由分发
            if path == "/" or path == "/index.html":
                return self._serve_index()

            # API路由
            if path.startswith("/api/"):
                return self._handle_api(method, path, body, query_params)

            # 静态文件
            return 404, {"error": "Not Found"}

        except Exception as e:
            return 500, {"error": str(e)}

    def _serve_index(self):
        """提供前端页面"""
        index_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web", "index.html")
        try:
            with open(index_path, "r", encoding="utf-8") as f:
                content = f.read()
            return 200, {"type": "html", "content": content}
        except FileNotFoundError:
            return 404, {"error": "index.html not found"}

    def _handle_api(self, method, path, body, query_params):
        """处理API请求"""
        query_params = query_params or {}

        # ===== 笔记 API =====
        if path == "/api/notes" and method == "GET":
            folder_id = query_params.get("folder_id")
            tag = query_params.get("tag")
            limit = int(query_params.get("limit", 50))
            offset = int(query_params.get("offset", 0))
            search = query_params.get("search")

            if search:
                notes = self.note_manager.search_notes(search, limit)
            else:
                notes = self.note_manager.list_notes(
                    folder_id=int(folder_id) if folder_id else None,
                    tag=tag,
                    limit=limit,
                    offset=offset
                )
            return 200, {"notes": notes, "total": len(notes)}

        if path == "/api/notes" and method == "POST":
            data = json.loads(body) if body else {}
            title = data.get("title", "").strip()
            content = data.get("content", "")
            folder_id = data.get("folder_id")
            tags = data.get("tags", [])

            if not title:
                return 400, {"error": "标题不能为空"}

            note = self.note_manager.create_note(title, content, folder_id, tags)
            return 201, {"note": note}

        # 单个笔记操作
        if path.startswith("/api/notes/") and method == "GET":
            note_id = int(path.split("/")[-1])
            note = self.note_manager.get_note(note_id)
            if not note:
                return 404, {"error": "笔记不存在"}
            return 200, {"note": note}

        if path.startswith("/api/notes/") and method == "PUT":
            note_id = int(path.split("/")[-1])
            data = json.loads(body) if body else {}
            note = self.note_manager.update_note(
                note_id,
                title=data.get("title"),
                content=data.get("content"),
                folder_id=data.get("folder_id"),
                tags=data.get("tags")
            )
            return 200, {"note": note}

        if path.startswith("/api/notes/") and method == "DELETE":
            note_id = int(path.split("/")[-1])
            self.note_manager.delete_note(note_id)
            return 200, {"message": "删除成功"}

        # ===== 搜索 API =====
        if path == "/api/search" and method == "GET":
            query = query_params.get("q", "")
            if not query:
                return 400, {"error": "请提供搜索关键词"}
            results = self.engine.search(query)
            return 200, {"results": results}

        # ===== 相似笔记 API =====
        if path.startswith("/api/notes/") and "/similar" in path:
            note_id = int(path.split("/")[3])
            similar = self.engine.find_similar_notes(note_id)
            return 200, {"similar": similar}

        # ===== 关键词 API =====
        if path.startswith("/api/notes/") and "/keywords" in path:
            note_id = int(path.split("/")[3])
            note = self.note_manager.get_note(note_id)
            if not note:
                return 404, {"error": "笔记不存在"}
            keywords = self.engine.extract_keywords(note["content"])
            return 200, {"keywords": keywords}

        # ===== 摘要 API =====
        if path.startswith("/api/notes/") and "/summary" in path:
            note_id = int(path.split("/")[3])
            note = self.note_manager.get_note(note_id)
            if not note:
                return 404, {"error": "笔记不存在"}
            summary = self.engine.generate_summary(note["content"])
            return 200, {"summary": summary}

        # ===== 标签 API =====
        if path == "/api/tags" and method == "GET":
            tags = self.note_manager.list_all_tags()
            return 200, {"tags": tags}

        # ===== 文件夹 API =====
        if path == "/api/folders" and method == "GET":
            folders = self.note_manager.list_folders()
            return 200, {"folders": folders}

        if path == "/api/folders" and method == "POST":
            data = json.loads(body) if body else {}
            name = data.get("name", "").strip()
            parent_id = data.get("parent_id")
            if not name:
                return 400, {"error": "文件夹名称不能为空"}
            folder = self.note_manager.create_folder(name, parent_id)
            return 201, {"folder": folder}

        if path.startswith("/api/folders/") and method == "DELETE":
            folder_id = int(path.split("/")[-1])
            self.note_manager.delete_folder(folder_id)
            return 200, {"message": "删除成功"}

        # ===== 知识图谱 API =====
        if path == "/api/graph" and method == "GET":
            graph_data = self.graph.get_graph_data()
            return 200, graph_data

        if path == "/api/graph" and method == "POST":
            data = json.loads(body) if body else {}
            note_ids = data.get("note_ids")
            result = self.graph.build_graph(note_ids)
            return 200, result

        if path == "/api/graph/stats" and method == "GET":
            stats = self.graph.get_graph_stats()
            return 200, stats

        if path.startswith("/api/graph/connections/") and method == "GET":
            note_id = int(path.split("/")[-1])
            connections = self.graph.get_node_connections(note_id)
            return 200, {"connections": connections}

        # ===== 导入 API =====
        if path == "/api/import" and method == "POST":
            data = json.loads(body) if body else {}
            file_path = data.get("file_path", "").strip()
            if not file_path:
                return 400, {"error": "请提供文件路径"}
            result = self.importer.import_file(file_path)
            return 200, result

        # ===== 统计 API =====
        if path == "/api/stats" and method == "GET":
            stats = self.storage.get_stats()
            return 200, stats

        # ===== 导出 API =====
        if path == "/api/export" and method == "GET":
            export_path = self.storage.export_json()
            return 200, {"path": export_path, "message": "导出成功"}

        # ===== 备份 API =====
        if path == "/api/backup" and method == "POST":
            backup_path = self.storage.backup()
            return 200, {"path": backup_path, "message": "备份成功"}

        return 404, {"error": "API not found"}


class RequestHandler(BaseHTTPRequestHandler):
    """HTTP请求处理器"""

    api = None

    def do_GET(self):
        """处理GET请求"""
        parsed = urllib.parse.urlparse(self.path)
        query_params = dict(urllib.parse.parse_qsl(parsed.query))
        status, data = self.api.handle_request("GET", parsed.path, query_params=query_params)
        self._send_response(status, data)

    def do_POST(self):
        """处理POST请求"""
        parsed = urllib.parse.urlparse(self.path)
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length).decode("utf-8") if content_length > 0 else None
        status, data = self.api.handle_request("POST", parsed.path, body=body)
        self._send_response(status, data)

    def do_PUT(self):
        """处理PUT请求"""
        parsed = urllib.parse.urlparse(self.path)
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length).decode("utf-8") if content_length > 0 else None
        status, data = self.api.handle_request("PUT", parsed.path, body=body)
        self._send_response(status, data)

    def do_DELETE(self):
        """处理DELETE请求"""
        parsed = urllib.parse.urlparse(self.path)
        status, data = self.api.handle_request("DELETE", parsed.path)
        self._send_response(status, data)

    def do_OPTIONS(self):
        """处理OPTIONS请求（CORS预检）"""
        self.send_response(200)
        self._set_cors_headers()
        self.end_headers()

    def _send_response(self, status, data):
        """发送HTTP响应"""
        if isinstance(data, dict) and data.get("type") == "html":
            # 返回HTML页面
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self._set_cors_headers()
            self.end_headers()
            self.wfile.write(data["content"].encode("utf-8"))
        else:
            # 返回JSON数据
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self._set_cors_headers()
            self.end_headers()
            response_json = json.dumps(data, ensure_ascii=False, default=str)
            self.wfile.write(response_json.encode("utf-8"))

    def _set_cors_headers(self):
        """设置CORS头"""
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def log_message(self, format, *args):
        """自定义日志格式"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        method = args[0] if args else ""
        path = args[1] if len(args) > 1 else ""
        status = args[2] if len(args) > 2 else ""
        print(f"[{timestamp}] {method} {path} -> {status}")


def start_web_server(host=None, port=None):
    """
    启动Web服务器
    :param host: 监听地址
    :param port: 监听端口
    """
    if host is None:
        host = Config.get("web_host", "127.0.0.1")
    if port is None:
        port = Config.get("web_port", 8080)

    # 初始化API
    RequestHandler.api = NoteMindAPI()

    server = HTTPServer((host, port), RequestHandler)
    print(f"""
╔══════════════════════════════════════════════════╗
║  NoteMind-Pro Web Server 已启动                  ║
║  访问地址: http://{host}:{port}              ║
║  按 Ctrl+C 停止服务器                            ║
╚══════════════════════════════════════════════════╝
""")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n服务器已停止")
        server.server_close()

"""
NoteMind-Pro - 主入口模块
统一入口，支持CLI和Web两种模式启动。
"""

import sys
import os

# 确保项目根目录在Python路径中
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import Config


def print_usage():
    """打印使用帮助"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║                    NoteMind-Pro v1.0.0                       ║
║          轻量级AI知识库笔记引擎 - 零核心依赖                  ║
╚══════════════════════════════════════════════════════════════╝

用法:
  python main.py [命令] [选项]

命令:
  cli          启动交互式CLI终端界面（默认）
  web          启动Web服务器
  import       导入文件
  export       导出所有数据
  backup       备份数据库
  stats        查看统计信息
  help         显示帮助

Web服务器选项:
  --host       监听地址（默认: 127.0.0.1）
  --port       监听端口（默认: 8080）

示例:
  python main.py                    # 启动CLI
  python main.py cli                # 启动CLI
  python main.py web                # 启动Web服务器 (127.0.0.1:8080)
  python main.py web --port 3000    # 启动Web服务器 (127.0.0.1:3000)
  python main.py web --host 0.0.0.0 # 启动Web服务器 (0.0.0.0:8080)
  python main.py import file.md     # 导入文件
  python main.py export             # 导出数据
  python main.py backup             # 备份数据库
  python main.py stats              # 查看统计
""")


def main():
    """主入口函数"""
    # 加载配置
    Config.load()
    Config.ensure_dirs()

    # 解析命令行参数
    args = sys.argv[1:]
    command = args[0].lower() if args else "cli"

    if command in ("help", "-h", "--help"):
        print_usage()
        return

    elif command == "cli":
        from cli import CLI
        cli = CLI()
        cli.run()

    elif command == "web":
        # 解析Web服务器参数
        host = Config.get("web_host", "127.0.0.1")
        port = Config.get("web_port", 8080)

        for i, arg in enumerate(args[1:], 1):
            if arg == "--host" and i < len(args) - 1:
                host = args[i + 1]
            elif arg == "--port" and i < len(args) - 1:
                try:
                    port = int(args[i + 1])
                except ValueError:
                    print(f"错误: 端口号必须是数字")
                    sys.exit(1)

        from web_app import start_web_server
        start_web_server(host, port)

    elif command == "import":
        if len(args) < 2:
            print("错误: 请指定要导入的文件路径")
            print("用法: python main.py import <文件路径> [标签1,标签2,...]")
            sys.exit(1)

        file_path = args[1]
        tags = []
        if len(args) > 2:
            tags = [t.strip() for t in args[2].split(",") if t.strip()]

        from document_importer import DocumentImporter
        from storage import Storage

        storage = Storage()
        importer = DocumentImporter()
        try:
            result = importer.import_file(file_path, tags=tags)
            if result.get("success"):
                print(f"导入成功！")
                if "title" in result:
                    print(f"  标题: {result['title']}")
                if "note_id" in result:
                    print(f"  ID: {result['note_id']}")
                if "success_count" in result:
                    print(f"  成功: {result['success_count']}/{result['total']}")
            else:
                print(f"导入失败: {result.get('error', '未知错误')}")
                sys.exit(1)
        except Exception as e:
            print(f"导入失败: {e}")
            sys.exit(1)

    elif command == "export":
        from storage import Storage
        storage = Storage()
        try:
            path = storage.export_json()
            print(f"数据已导出到: {path}")
        except Exception as e:
            print(f"导出失败: {e}")
            sys.exit(1)

    elif command == "backup":
        from storage import Storage
        storage = Storage()
        try:
            path = storage.backup()
            print(f"数据库已备份到: {path}")
        except Exception as e:
            print(f"备份失败: {e}")
            sys.exit(1)

    elif command == "stats":
        from storage import Storage
        storage = Storage()
        try:
            stats = storage.get_stats()
            print(f"\n{'='*40}")
            print(f"  NoteMind-Pro 系统统计")
            print(f"{'='*40}")
            print(f"  笔记数量:   {stats['note_count']}")
            print(f"  文件夹数量: {stats['folder_count']}")
            print(f"  标签数量:   {stats['tag_count']}")
            print(f"  图谱节点:   {stats['graph_node_count']}")
            print(f"  图谱边数:   {stats['graph_edge_count']}")
            print(f"  数据库大小: {stats['db_size_human']}")
            print(f"{'='*40}\n")
        except Exception as e:
            print(f"获取统计信息失败: {e}")
            sys.exit(1)

    else:
        print(f"未知命令: {command}")
        print("运行 'python main.py help' 查看帮助")
        sys.exit(1)


if __name__ == "__main__":
    main()

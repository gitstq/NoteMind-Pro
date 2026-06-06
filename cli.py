"""
NoteMind-Pro - CLI终端界面
提供交互式命令行界面，支持所有核心操作，彩色输出和帮助系统。
"""

import sys
import os
import readline  # 用于命令历史
from storage import Storage
from note_manager import NoteManager
from knowledge_engine import KnowledgeEngine
from knowledge_graph import KnowledgeGraph
from document_importer import DocumentImporter
from config import Config


class Colors:
    """ANSI颜色码"""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    # 前景色
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    # 背景色
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_BLUE = "\033[44m"

    # 亮色
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"


def colorize(text, color):
    """为文本添加颜色"""
    return f"{color}{text}{Colors.RESET}"


def bold(text):
    """加粗文本"""
    return colorize(text, Colors.BOLD)


def print_banner():
    """打印欢迎横幅"""
    banner = f"""
{Colors.BRIGHT_CYAN}╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   {Colors.BRIGHT_WHITE}██╗  ██╗ █████╗  ██████╗██╗  ██╗███████╗██████╗     {Colors.BRIGHT_CYAN}║
║   {Colors.BRIGHT_WHITE}██║  ██║██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗    {Colors.BRIGHT_CYAN}║
║   {Colors.BRIGHT_WHITE}███████║███████║██║     █████╔╝ █████╗  ██║  ██║   {Colors.BRIGHT_CYAN}║
║   {Colors.BRIGHT_WHITE}██╔══██║██╔══██║██║     ██╔═██╗ ██╔══╝  ██║  ██║   {Colors.BRIGHT_CYAN}║
║   {Colors.BRIGHT_WHITE}██║  ██║██║  ██║╚██████╗██║  ██╗███████╗██████╔╝   {Colors.BRIGHT_CYAN}║
║   {Colors.BRIGHT_WHITE}╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═════╝    {Colors.BRIGHT_CYAN}║
║                                                              ║
║   {Colors.YELLOW}轻量级AI知识库笔记引擎 v{Config.get('version', '1.0.0')}{Colors.BRIGHT_CYAN}                        ║
║   {Colors.DIM}零核心依赖 | 本地知识管理 | 智能问答{Colors.BRIGHT_CYAN}                       ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝{Colors.RESET}
"""
    print(banner)


def print_help():
    """打印帮助信息"""
    help_text = f"""
{bold('可用命令:')}

{colorize('笔记管理:', Colors.BRIGHT_CYAN)}
  {colorize('new', Colors.GREEN)}          创建新笔记
  {colorize('edit <id>', Colors.GREEN)}    编辑笔记
  {colorize('view <id>', Colors.GREEN)}    查看笔记详情
  {colorize('delete <id>', Colors.GREEN)}  删除笔记
  {colorize('list', Colors.GREEN)}         列出所有笔记
  {colorize('search <关键词>', Colors.GREEN)}  搜索笔记

{colorize('标签管理:', Colors.BRIGHT_CYAN)}
  {colorize('tags', Colors.YELLOW)}              列出所有标签
  {colorize('tag <id> <标签>', Colors.YELLOW)}   为笔记添加标签
  {colorize('untag <id> <标签>', Colors.YELLOW)} 从笔记移除标签

{colorize('文件夹管理:', Colors.BRIGHT_CYAN)}
  {colorize('folders', Colors.MAGENTA)}          列出所有文件夹
  {colorize('mkdir <名称>', Colors.MAGENTA)}     创建文件夹
  {colorize('rmdir <id>', Colors.MAGENTA)}       删除文件夹

{colorize('知识引擎:', Colors.BRIGHT_CYAN)}
  {colorize('similar <id>', Colors.BLUE)}        查找相似笔记
  {colorize('keywords <id>', Colors.BLUE)}       提取关键词
  {colorize('summary <id>', Colors.BLUE)}        生成摘要
  {colorize('ask <问题>', Colors.BLUE)}          智能问答

{colorize('知识图谱:', Colors.BRIGHT_CYAN)}
  {colorize('graph', Colors.BRIGHT_MAGENTA)}     构建知识图谱
  {colorize('graph info', Colors.BRIGHT_MAGENTA)}  图谱统计信息
  {colorize('graph path <id1> <id2>', Colors.BRIGHT_MAGENTA)}  查找路径

{colorize('导入导出:', Colors.BRIGHT_CYAN)}
  {colorize('import <文件路径>', Colors.BRIGHT_GREEN)}   导入文件
  {colorize('import-dir <目录>', Colors.BRIGHT_GREEN)}  批量导入目录
  {colorize('export', Colors.BRIGHT_GREEN)}             导出数据
  {colorize('backup', Colors.BRIGHT_GREEN)}              备份数据库

{colorize('系统:', Colors.BRIGHT_CYAN)}
  {colorize('stats', Colors.WHITE)}           查看统计信息
  {colorize('config', Colors.WHITE)}          查看配置
  {colorize('help', Colors.WHITE)}            显示帮助
  {colorize('clear', Colors.WHITE)}           清屏
  {colorize('quit', Colors.RED)}             退出程序
"""
    print(help_text)


class CLI:
    """CLI终端界面"""

    def __init__(self):
        """初始化CLI"""
        self.storage = Storage()
        self.note_manager = NoteManager(self.storage)
        self.engine = KnowledgeEngine(self.storage)
        self.graph = KnowledgeGraph(self.storage, self.engine)
        self.importer = DocumentImporter(self.note_manager)
        self.running = True

    def run(self):
        """运行CLI主循环"""
        print_banner()
        print(f"输入 {bold('help')} 查看可用命令\n")

        while self.running:
            try:
                prompt = colorize("NoteMind> ", Colors.BRIGHT_GREEN)
                user_input = input(prompt).strip()

                if not user_input:
                    continue

                self._process_command(user_input)

            except KeyboardInterrupt:
                print(f"\n{colorize('使用 quit 命令退出', Colors.YELLOW)}")
            except EOFError:
                print(f"\n{colorize('再见！', Colors.BRIGHT_CYAN)}")
                break
            except Exception as e:
                print(colorize(f'错误: {e}', Colors.RED))

    def _process_command(self, user_input):
        """处理用户命令"""
        parts = user_input.split(maxsplit=1)
        cmd = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""

        # 命令映射
        commands = {
            "new": self._cmd_new,
            "create": self._cmd_new,
            "edit": self._cmd_edit,
            "view": self._cmd_view,
            "show": self._cmd_view,
            "delete": self._cmd_delete,
            "del": self._cmd_delete,
            "rm": self._cmd_delete,
            "list": self._cmd_list,
            "ls": self._cmd_list,
            "search": self._cmd_search,
            "find": self._cmd_search,
            "tags": self._cmd_tags,
            "tag": self._cmd_tag,
            "untag": self._cmd_untag,
            "folders": self._cmd_folders,
            "mkdir": self._cmd_mkdir,
            "rmdir": self._cmd_rmdir,
            "similar": self._cmd_similar,
            "keywords": self._cmd_keywords,
            "kw": self._cmd_keywords,
            "summary": self._cmd_summary,
            "ask": self._cmd_ask,
            "graph": self._cmd_graph,
            "import": self._cmd_import,
            "import-dir": self._cmd_import_dir,
            "export": self._cmd_export,
            "backup": self._cmd_backup,
            "stats": self._cmd_stats,
            "stat": self._cmd_stats,
            "config": self._cmd_config,
            "help": lambda a: print_help(),
            "h": lambda a: print_help(),
            "?": lambda a: print_help(),
            "clear": lambda a: self._clear_screen(),
            "cls": lambda a: self._clear_screen(),
            "quit": lambda a: self._quit(),
            "exit": lambda a: self._quit(),
            "q": lambda a: self._quit(),
        }

        handler = commands.get(cmd)
        if handler:
            handler(args)
        else:
            print(colorize(f'未知命令: {cmd}，输入 help 查看帮助', Colors.RED))

    # ==================== 笔记命令 ====================

    def _cmd_new(self, args):
        """创建新笔记"""
        print(f"\n{bold('--- 创建新笔记 ---')}")
        title = input(colorize("标题: ", Colors.BRIGHT_CYAN)).strip()
        if not title:
            print(f"{colorize('标题不能为空！', Colors.RED)}")
            return

        print(colorize("内容 (输入 END 结束):", Colors.BRIGHT_CYAN))
        lines = []
        while True:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)
        content = "\n".join(lines)

        # 标签
        tags_str = input(colorize("标签 (逗号分隔，回车跳过): ", Colors.BRIGHT_CYAN)).strip()
        tags = [t.strip() for t in tags_str.split(",") if t.strip()] if tags_str else []

        # 文件夹
        folders = self.note_manager.list_folders()
        folder_id = None
        if folders:
            print(f"{colorize('可用文件夹:', Colors.YELLOW)}")
            for f in folders:
                print(f"  [{f['id']}] {f['name']} ({f['note_count']}篇笔记)")
            folder_str = input(colorize("文件夹ID (回车跳过): ", Colors.BRIGHT_CYAN)).strip()
            if folder_str:
                try:
                    folder_id = int(folder_str)
                except ValueError:
                    pass

        note = self.note_manager.create_note(title, content, folder_id, tags)
        nid = note["id"]
        print(f"\n{colorize(f'笔记创建成功！ID: {nid}', Colors.BRIGHT_GREEN)}")

    def _cmd_edit(self, args):
        """编辑笔记"""
        if not args:
            print(f"{colorize('请指定笔记ID', Colors.RED)}")
            return

        try:
            note_id = int(args.strip())
        except ValueError:
            print(f"{colorize('无效的笔记ID', Colors.RED)}")
            return

        note = self.note_manager.get_note(note_id)
        if not note:
            print(colorize(f'笔记 {note_id} 不存在', Colors.RED))
            return

        print(f"\n{bold('--- 编辑笔记 ---')}")
        print(f"当前标题: {note['title']}")
        new_title = input(colorize("新标题 (回车保持不变): ", Colors.BRIGHT_CYAN)).strip()

        print(f"当前内容 (前100字): {note['content'][:100]}...")
        print(colorize("新内容 (输入 END 结束, 空行保持不变):", Colors.BRIGHT_CYAN))
        lines = []
        while True:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)
        new_content = "\n".join(lines)

        # 更新
        update_kwargs = {}
        if new_title:
            update_kwargs["title"] = new_title
        if lines:  # 如果有输入内容
            update_kwargs["content"] = new_content

        if update_kwargs:
            self.note_manager.update_note(note_id, **update_kwargs)
            print(f"\n{colorize('笔记更新成功！', Colors.BRIGHT_GREEN)}")
        else:
            print(f"{colorize('没有修改', Colors.YELLOW)}")

    def _cmd_view(self, args):
        """查看笔记详情"""
        if not args:
            print(f"{colorize('请指定笔记ID', Colors.RED)}")
            return

        try:
            note_id = int(args.strip())
        except ValueError:
            print(f"{colorize('无效的笔记ID', Colors.RED)}")
            return

        note = self.note_manager.get_note(note_id)
        if not note:
            print(colorize(f'笔记 {note_id} 不存在', Colors.RED))
            return

        # 显示笔记详情
        print(f"\n{colorize('═' * 60, Colors.BRIGHT_CYAN)}")
        print(f"{bold(note['title'])}")
        print(f"{colorize('═' * 60, Colors.BRIGHT_CYAN)}")
        print(f"{colorize('ID:', Colors.DIM)} {note['id']}")
        print(f"{colorize('文件夹:', Colors.DIM)} {note.get('folder_name') or '无'}")
        print(f"{colorize('标签:', Colors.DIM)} {', '.join(note.get('tags', [])) or '无'}")
        print(f"{colorize('字数:', Colors.DIM)} {note['word_count']}")
        print(f"{colorize('创建:', Colors.DIM)} {note['created_at']}")
        print(f"{colorize('更新:', Colors.DIM)} {note['updated_at']}")
        print(f"{colorize('─' * 60, Colors.BRIGHT_CYAN)}")
        print(note['content'])
        print(f"{colorize('═' * 60, Colors.BRIGHT_CYAN)}")

    def _cmd_delete(self, args):
        """删除笔记"""
        if not args:
            print(f"{colorize('请指定笔记ID', Colors.RED)}")
            return

        try:
            note_id = int(args.strip())
        except ValueError:
            print(f"{colorize('无效的笔记ID', Colors.RED)}")
            return

        note = self.note_manager.get_note(note_id)
        if not note:
            print(colorize(f'笔记 {note_id} 不存在', Colors.RED))
            return

        confirm = input(colorize(f'确定删除笔记 "{note["title"]}"? (y/N): ', Colors.RED)).strip().lower()
        if confirm == 'y':
            self.note_manager.delete_note(note_id)
            print(f"{colorize('笔记已删除', Colors.BRIGHT_GREEN)}")
        else:
            print(f"{colorize('已取消', Colors.YELLOW)}")

    def _cmd_list(self, args):
        """列出笔记"""
        notes = self.note_manager.list_notes(limit=Config.get("cli_page_size", 10))

        if not notes:
            print(f"{colorize('暂无笔记', Colors.YELLOW)}")
            return

        print(f"\n{bold('--- 笔记列表 ---')}")
        print(colorize(f'共 {len(notes)} 篇笔记:', Colors.DIM) + "\n")

        for note in notes:
            tags_str = f" [{', '.join(note['tags'][:3])}]" if note['tags'] else ""
            title_display = note['title'][:40] + "..." if len(note['title']) > 40 else note['title']
            nid = note["id"]
            wc = note["word_count"]
            ua = note["updated_at"]
            print(f"  {colorize(f'[{nid}]', Colors.BRIGHT_CYAN)} {bold(title_display)}{colorize(tags_str, Colors.YELLOW)}")
            print(f"      {colorize(f'{wc}字 | {ua}', Colors.DIM)}")

    def _cmd_search(self, args):
        """搜索笔记"""
        if not args:
            print(f"{colorize('请输入搜索关键词', Colors.RED)}")
            return

        print(f"\n{bold(f'--- 搜索: {args} ---')}\n")
        results = self.engine.search(args)

        if not results:
            print(f"{colorize('未找到相关笔记', Colors.YELLOW)}")
            return

        for result in results:
            score_color = Colors.BRIGHT_GREEN if result["score"] > 0.5 else Colors.YELLOW if result["score"] > 0.2 else Colors.DIM
            rnid = result["note_id"]
            rscore = result["score"]
            print(f"  {colorize(f'[{rnid}]', Colors.BRIGHT_CYAN)} {bold(result['title'])}")
            print(f"      {colorize(f'相似度: {rscore:.2%}', score_color)}")
            print(f"      {colorize(result['content_preview'][:80], Colors.DIM)}")
            print()

    # ==================== 标签命令 ====================

    def _cmd_tags(self, args):
        """列出所有标签"""
        tags = self.note_manager.list_all_tags()
        if not tags:
            print(f"{colorize('暂无标签', Colors.YELLOW)}")
            return

        print(f"\n{bold('--- 标签列表 ---')}\n")
        for tag in tags:
            tid = tag["id"]
            tnc = tag["note_count"]
            print(f"  {colorize(f'[{tid}]', Colors.BRIGHT_CYAN)} {bold(tag['name'])} {colorize(f'({tnc}篇笔记)', Colors.DIM)}")

    def _cmd_tag(self, args):
        """为笔记添加标签"""
        parts = args.strip().split(maxsplit=1)
        if len(parts) < 2:
            print(f"{colorize('用法: tag <笔记ID> <标签名>', Colors.RED)}")
            return

        try:
            note_id = int(parts[0])
            tag_name = parts[1].strip()
        except ValueError:
            print(f"{colorize('无效的笔记ID', Colors.RED)}")
            return

        self.note_manager.add_tag_to_note(note_id, tag_name)
        print(colorize(f'已为笔记 {note_id} 添加标签 "{tag_name}"', Colors.BRIGHT_GREEN))

    def _cmd_untag(self, args):
        """从笔记移除标签"""
        parts = args.strip().split(maxsplit=1)
        if len(parts) < 2:
            print(f"{colorize('用法: untag <笔记ID> <标签名>', Colors.RED)}")
            return

        try:
            note_id = int(parts[0])
            tag_name = parts[1].strip()
        except ValueError:
            print(f"{colorize('无效的笔记ID', Colors.RED)}")
            return

        self.note_manager.remove_tag_from_note(note_id, tag_name)
        print(colorize(f'已从笔记 {note_id} 移除标签 "{tag_name}"', Colors.BRIGHT_GREEN))

    # ==================== 文件夹命令 ====================

    def _cmd_folders(self, args):
        """列出文件夹"""
        folders = self.note_manager.list_folders()
        if not folders:
            print(f"{colorize('暂无文件夹', Colors.YELLOW)}")
            return

        print(f"\n{bold('--- 文件夹列表 ---')}\n")
        for folder in folders:
            fid = folder["id"]
            fnc = folder["note_count"]
            print(f"  {colorize(f'[{fid}]', Colors.BRIGHT_CYAN)} {bold(folder['name'])} {colorize(f'({fnc}篇笔记)', Colors.DIM)}")

    def _cmd_mkdir(self, args):
        """创建文件夹"""
        if not args:
            print(f"{colorize('请指定文件夹名称', Colors.RED)}")
            return

        folder = self.note_manager.create_folder(args.strip())
        foid = folder["id"]
        print(f"\n{colorize(f'文件夹创建成功！ID: {foid}', Colors.BRIGHT_GREEN)}")

    def _cmd_rmdir(self, args):
        """删除文件夹"""
        if not args:
            print(f"{colorize('请指定文件夹ID', Colors.RED)}")
            return

        try:
            folder_id = int(args.strip())
        except ValueError:
            print(f"{colorize('无效的文件夹ID', Colors.RED)}")
            return

        self.note_manager.delete_folder(folder_id)
        print(f"{colorize('文件夹已删除', Colors.BRIGHT_GREEN)}")

    # ==================== 知识引擎命令 ====================

    def _cmd_similar(self, args):
        """查找相似笔记"""
        if not args:
            print(f"{colorize('请指定笔记ID', Colors.RED)}")
            return

        try:
            note_id = int(args.strip())
        except ValueError:
            print(f"{colorize('无效的笔记ID', Colors.RED)}")
            return

        note = self.note_manager.get_note(note_id)
        if not note:
            print(colorize(f'笔记 {note_id} 不存在', Colors.RED))
            return

        ntitle = note["title"]
        header = '--- 与 "' + ntitle + '" 相似的笔记 ---'
        print(f"\n{bold(header)}\n")
        similar = self.engine.find_similar_notes(note_id)

        if not similar:
            print(f"{colorize('未找到相似笔记', Colors.YELLOW)}")
            return

        for s in similar:
            score_color = Colors.BRIGHT_GREEN if s["score"] > 0.3 else Colors.YELLOW
            snid = s["note_id"]
            sscore = s["score"]
            print(f"  {colorize(f'[{snid}]', Colors.BRIGHT_CYAN)} {bold(s['title'])} {colorize(f'({sscore:.2%})', score_color)}")

    def _cmd_keywords(self, args):
        """提取关键词"""
        if not args:
            print(f"{colorize('请指定笔记ID', Colors.RED)}")
            return

        try:
            note_id = int(args.strip())
        except ValueError:
            print(f"{colorize('无效的笔记ID', Colors.RED)}")
            return

        note = self.note_manager.get_note(note_id)
        if not note:
            print(colorize(f'笔记 {note_id} 不存在', Colors.RED))
            return

        keywords = self.engine.extract_keywords(note["content"], top_n=15)
        if not keywords:
            print(f"{colorize('未能提取关键词', Colors.YELLOW)}")
            return

        kwtitle = note["title"]
        header = '--- "' + kwtitle + '" 的关键词 ---'
        print(f"\n{bold(header)}\n")
        for i, (kw, score) in enumerate(keywords, 1):
            bar_len = int(score * 30)
            bar = colorize("█" * bar_len, Colors.BRIGHT_CYAN)
            print(f"  {colorize(f'{i:2d}.', Colors.DIM)} {bold(kw):15s} {bar} {colorize(f'{score:.3f}', Colors.DIM)}")

    def _cmd_summary(self, args):
        """生成摘要"""
        if not args:
            print(f"{colorize('请指定笔记ID', Colors.RED)}")
            return

        try:
            note_id = int(args.strip())
        except ValueError:
            print(f"{colorize('无效的笔记ID', Colors.RED)}")
            return

        note = self.note_manager.get_note(note_id)
        if not note:
            print(colorize(f'笔记 {note_id} 不存在', Colors.RED))
            return

        summary = self.engine.generate_summary(note["content"])
        stitle = note["title"]
        header = '--- "' + stitle + '" 的摘要 ---'
        print(f"\n{bold(header)}")
        print(f"{colorize(summary, Colors.BRIGHT_WHITE)}\n")

    def _cmd_ask(self, args):
        """智能问答"""
        if not args:
            print(f"{colorize('请输入问题', Colors.RED)}")
            return

        print(f"\n{bold(f'--- 问答: {args} ---')}\n")
        results = self.engine.search(args, limit=5)

        if not results:
            print(f"{colorize('未找到相关笔记来回答您的问题', Colors.YELLOW)}")
            return

        print(f"{colorize('根据知识库，以下笔记可能包含答案:', Colors.BRIGHT_CYAN)}\n")
        for i, result in enumerate(results, 1):
            rscore = result["score"]
            print(f"  {colorize(f'{i}.', Colors.BRIGHT_CYAN)} {bold(result['title'])} {colorize(f'(相关度: {rscore:.1%})', Colors.DIM)}")
            print(f"     {colorize(result['content_preview'][:100], Colors.DIM)}")
            print()

    # ==================== 知识图谱命令 ====================

    def _cmd_graph(self, args):
        """知识图谱操作"""
        if not args or args.strip() == "":
            # 构建图谱
            print(f"{colorize('正在构建知识图谱...', Colors.BRIGHT_CYAN)}")
            result = self.graph.build_graph()
            print(f"{colorize(result['message'], Colors.BRIGHT_GREEN)}")
            return

        sub_cmd = args.strip().split()[0].lower()

        if sub_cmd == "info":
            stats = self.graph.get_graph_stats()
            print(f"\n{bold('--- 知识图谱统计 ---')}")
            print(f"  节点数: {stats['node_count']}")
            print(f"  边数: {stats['edge_count']}")
            print(f"  平均连接数: {stats['avg_connections']}")
            if stats['hub_nodes']:
                print(f"\n  {colorize('核心节点:', Colors.BRIGHT_CYAN)}")
                for hub in stats['hub_nodes']:
                    print(f"    [{hub['note_id']}] {hub['label']} ({hub['connections']}个连接)")

        elif sub_cmd == "path":
            parts = args.strip().split()
            if len(parts) < 3:
                print(f"{colorize('用法: graph path <笔记ID1> <笔记ID2>', Colors.RED)}")
                return
            try:
                id1, id2 = int(parts[1]), int(parts[2])
            except ValueError:
                print(f"{colorize('无效的笔记ID', Colors.RED)}")
                return

            path = self.graph.find_path(id1, id2)
            if path:
                print(f"{colorize('路径:', Colors.BRIGHT_GREEN)} {' -> '.join(str(p) for p in path)}")
            else:
                print(f"{colorize('未找到路径', Colors.YELLOW)}")

        elif sub_cmd == "build":
            print(f"{colorize('正在构建知识图谱...', Colors.BRIGHT_CYAN)}")
            result = self.graph.build_graph()
            print(f"{colorize(result['message'], Colors.BRIGHT_GREEN)}")

        else:
            print(colorize(f'未知图谱命令: {sub_cmd}', Colors.RED))

    # ==================== 导入导出命令 ====================

    def _cmd_import(self, args):
        """导入文件"""
        if not args:
            print(f"{colorize('请指定文件路径', Colors.RED)}")
            return

        file_path = args.strip().strip('"').strip("'")
        print(colorize(f'正在导入: {file_path}', Colors.BRIGHT_CYAN))

        try:
            result = self.importer.import_file(file_path)
            if result.get("success"):
                print(colorize('导入成功！', Colors.BRIGHT_GREEN))
                if "title" in result:
                    print(f"  标题: {result['title']}")
                if "note_id" in result:
                    print(f"  ID: {result['note_id']}")
                if "word_count" in result:
                    print(f"  字数: {result['word_count']}")
                if "success_count" in result:
                    print(f"  成功导入: {result['success_count']}/{result['total']}")
            else:
                err_msg = result.get("error", "未知错误")
                print(colorize(f'导入失败: {err_msg}', Colors.RED))
        except Exception as e:
            print(colorize(f'导入失败: {e}', Colors.RED))

    def _cmd_import_dir(self, args):
        """批量导入目录"""
        if not args:
            print(f"{colorize('请指定目录路径', Colors.RED)}")
            return

        dir_path = args.strip().strip('"').strip("'")
        print(colorize(f'正在导入目录: {dir_path}', Colors.BRIGHT_CYAN))

        try:
            result = self.importer.import_directory(dir_path, recursive=True)
            sc = result["success_count"]
            tt = result["total"]
            print(colorize(f'导入完成！成功: {sc}/{tt}', Colors.BRIGHT_GREEN))
            if result["fail_count"] > 0:
                fc = result["fail_count"]
                print(colorize(f'失败: {fc}', Colors.RED))
        except Exception as e:
            print(colorize(f'导入失败: {e}', Colors.RED))

    def _cmd_export(self, args):
        """导出数据"""
        try:
            path = self.storage.export_json()
            print(colorize(f'数据已导出: {path}', Colors.BRIGHT_GREEN))
        except Exception as e:
            print(colorize(f'导出失败: {e}', Colors.RED))

    def _cmd_backup(self, args):
        """备份数据库"""
        try:
            path = self.storage.backup()
            print(colorize(f'数据库已备份: {path}', Colors.BRIGHT_GREEN))
        except Exception as e:
            print(colorize(f'备份失败: {e}', Colors.RED))

    # ==================== 系统命令 ====================

    def _cmd_stats(self, args):
        """查看统计信息"""
        stats = self.storage.get_stats()
        print(f"\n{bold('--- 系统统计 ---')}")
        print(f"  笔记数量: {colorize(str(stats['note_count']), Colors.BRIGHT_CYAN)}")
        print(f"  文件夹数量: {colorize(str(stats['folder_count']), Colors.BRIGHT_CYAN)}")
        print(f"  标签数量: {colorize(str(stats['tag_count']), Colors.BRIGHT_CYAN)}")
        print(f"  图谱节点: {colorize(str(stats['graph_node_count']), Colors.BRIGHT_CYAN)}")
        print(f"  图谱边数: {colorize(str(stats['graph_edge_count']), Colors.BRIGHT_CYAN)}")
        print(f"  数据库大小: {colorize(stats['db_size_human'], Colors.BRIGHT_CYAN)}")

    def _cmd_config(self, args):
        """查看配置"""
        config = Config.get_all()
        print(f"\n{bold('--- 当前配置 ---')}\n")
        for key, value in config.items():
            print(f"  {colorize(key, Colors.BRIGHT_CYAN)}: {value}")

    @staticmethod
    def _clear_screen():
        """清屏"""
        os.system('clear' if os.name != 'nt' else 'cls')

    def _quit(self, args=None):
        """退出"""
        print(f"\n{colorize('再见！感谢使用 NoteMind-Pro', Colors.BRIGHT_CYAN)}")
        self.running = False

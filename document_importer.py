"""
NoteMind-Pro - 文档导入模块
支持导入 TXT、Markdown、JSON、CSV 格式的文件，以及批量导入。
"""

import os
import json
import csv
import re
from datetime import datetime
from note_manager import NoteManager


class DocumentImporter:
    """文档导入器"""

    def __init__(self, note_manager=None):
        """
        初始化文档导入器
        :param note_manager: NoteManager实例
        """
        self.note_manager = note_manager or NoteManager()

    def import_file(self, file_path, folder_id=None, tags=None):
        """
        根据文件扩展名自动选择导入方式
        :param file_path: 文件路径
        :param folder_id: 导入到指定文件夹
        :param tags: 添加标签列表
        :return: 导入结果字典
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")

        ext = os.path.splitext(file_path)[1].lower()
        basename = os.path.basename(file_path)

        try:
            if ext == '.txt':
                result = self.import_txt(file_path, folder_id, tags)
            elif ext in ('.md', '.markdown'):
                result = self.import_markdown(file_path, folder_id, tags)
            elif ext == '.json':
                result = self.import_json(file_path, folder_id, tags)
            elif ext == '.csv':
                result = self.import_csv(file_path, folder_id, tags)
            else:
                # 未知格式尝试作为纯文本导入
                result = self.import_txt(file_path, folder_id, tags)
                result["format"] = "text(自动检测)"

            result["filename"] = basename
            return result
        except Exception as e:
            raise RuntimeError(f"导入文件 '{basename}' 失败: {e}")

    def import_txt(self, file_path, folder_id=None, tags=None):
        """
        导入TXT文件
        :param file_path: 文件路径
        :param folder_id: 文件夹ID
        :param tags: 标签列表
        :return: 导入结果
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # 尝试从第一行提取标题
            lines = content.strip().split('\n')
            title = os.path.splitext(os.path.basename(file_path))[0]
            if lines and lines[0].strip():
                # 如果第一行较短，用作标题
                if len(lines[0].strip()) < 100:
                    title = lines[0].strip()
                    content = '\n'.join(lines[1:]).strip()

            note = self.note_manager.create_note(
                title=title,
                content=content,
                folder_id=folder_id,
                tags=tags or []
            )

            return {
                "format": "txt",
                "note_id": note["id"],
                "title": note["title"],
                "word_count": note["word_count"],
                "success": True,
            }
        except UnicodeDecodeError:
            # 尝试其他编码
            try:
                with open(file_path, 'r', encoding='gbk') as f:
                    content = f.read()
                lines = content.strip().split('\n')
                title = os.path.splitext(os.path.basename(file_path))[0]
                if lines and len(lines[0].strip()) < 100:
                    title = lines[0].strip()
                    content = '\n'.join(lines[1:]).strip()

                note = self.note_manager.create_note(
                    title=title,
                    content=content,
                    folder_id=folder_id,
                    tags=tags or []
                )
                return {
                    "format": "txt",
                    "note_id": note["id"],
                    "title": note["title"],
                    "word_count": note["word_count"],
                    "success": True,
                }
            except Exception as e:
                return {"format": "txt", "success": False, "error": f"编码错误: {e}"}
        except Exception as e:
            return {"format": "txt", "success": False, "error": str(e)}

    def import_markdown(self, file_path, folder_id=None, tags=None):
        """
        导入Markdown文件
        :param file_path: 文件路径
        :param folder_id: 文件夹ID
        :param tags: 标签列表
        :return: 导入结果
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # 从Markdown标题提取笔记标题
            title = os.path.splitext(os.path.basename(file_path))[0]
            lines = content.strip().split('\n')

            for line in lines:
                line = line.strip()
                # 匹配 # 标题
                match = re.match(r'^#{1,6}\s+(.+)$', line)
                if match:
                    title = match.group(1).strip()
                    break

            # 提取Markdown中的标签（#tag格式）
            md_tags = list(set(re.findall(r'(?:^|\s)#(\w+)(?:\s|$)', content)))
            all_tags = list(set((tags or []) + md_tags))

            note = self.note_manager.create_note(
                title=title,
                content=content,
                folder_id=folder_id,
                tags=all_tags
            )

            return {
                "format": "markdown",
                "note_id": note["id"],
                "title": note["title"],
                "word_count": note["word_count"],
                "tags": all_tags,
                "success": True,
            }
        except UnicodeDecodeError:
            try:
                with open(file_path, 'r', encoding='gbk') as f:
                    content = f.read()
                title = os.path.splitext(os.path.basename(file_path))[0]
                note = self.note_manager.create_note(
                    title=title,
                    content=content,
                    folder_id=folder_id,
                    tags=tags or []
                )
                return {
                    "format": "markdown",
                    "note_id": note["id"],
                    "title": note["title"],
                    "word_count": note["word_count"],
                    "success": True,
                }
            except Exception as e:
                return {"format": "markdown", "success": False, "error": str(e)}
        except Exception as e:
            return {"format": "markdown", "success": False, "error": str(e)}

    def import_json(self, file_path, folder_id=None, tags=None):
        """
        导入JSON文件
        支持两种格式：
        1. 单条笔记: {"title": "...", "content": "...", "tags": [...]}
        2. 笔记数组: [{"title": "...", "content": "..."}, ...]
        3. NoteMind-Pro导出格式
        :param file_path: 文件路径
        :param folder_id: 文件夹ID
        :param tags: 标签列表
        :return: 导入结果
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            results = []

            # NoteMind-Pro导出格式
            if isinstance(data, dict) and "notes" in data:
                for note_data in data["notes"]:
                    note_tags = note_data.get("tags", []) if isinstance(note_data.get("tags"), list) else []
                    note_tags = list(set(note_tags + (tags or [])))
                    try:
                        note = self.note_manager.create_note(
                            title=note_data.get("title", "未命名笔记"),
                            content=note_data.get("content", ""),
                            folder_id=folder_id,
                            tags=note_tags
                        )
                        results.append({
                            "note_id": note["id"],
                            "title": note["title"],
                            "success": True,
                        })
                    except Exception as e:
                        results.append({"success": False, "error": str(e)})

            # 笔记数组格式
            elif isinstance(data, list):
                for item in data:
                    if isinstance(item, dict):
                        note_tags = item.get("tags", []) if isinstance(item.get("tags"), list) else []
                        note_tags = list(set(note_tags + (tags or [])))
                        try:
                            note = self.note_manager.create_note(
                                title=item.get("title", "未命名笔记"),
                                content=item.get("content", item.get("text", "")),
                                folder_id=folder_id,
                                tags=note_tags
                            )
                            results.append({
                                "note_id": note["id"],
                                "title": note["title"],
                                "success": True,
                            })
                        except Exception as e:
                            results.append({"success": False, "error": str(e)})

            # 单条笔记格式
            elif isinstance(data, dict):
                note_tags = data.get("tags", []) if isinstance(data.get("tags"), list) else []
                note_tags = list(set(note_tags + (tags or [])))
                note = self.note_manager.create_note(
                    title=data.get("title", "未命名笔记"),
                    content=data.get("content", data.get("text", "")),
                    folder_id=folder_id,
                    tags=note_tags
                )
                results.append({
                    "note_id": note["id"],
                    "title": note["title"],
                    "success": True,
                })
            else:
                return {"format": "json", "success": False, "error": "不支持的JSON格式"}

            success_count = sum(1 for r in results if r.get("success"))
            return {
                "format": "json",
                "total": len(results),
                "success_count": success_count,
                "results": results,
                "success": success_count > 0,
            }
        except (json.JSONDecodeError, IOError) as e:
            return {"format": "json", "success": False, "error": str(e)}

    def import_csv(self, file_path, folder_id=None, tags=None):
        """
        导入CSV文件
        支持格式：title,content,tags（第一行为表头）
        :param file_path: 文件路径
        :param folder_id: 文件夹ID
        :param tags: 标签列表
        :return: 导入结果
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                if not reader.fieldnames:
                    return {"format": "csv", "success": False, "error": "CSV文件为空"}

                results = []
                for row in reader:
                    try:
                        title = row.get("title", row.get("标题", "未命名笔记"))
                        content = row.get("content", row.get("内容", row.get("text", "")))
                        row_tags = row.get("tags", row.get("标签", ""))
                        if isinstance(row_tags, str):
                            row_tags = [t.strip() for t in row_tags.split(",") if t.strip()]
                        else:
                            row_tags = []

                        all_tags = list(set(row_tags + (tags or [])))
                        note = self.note_manager.create_note(
                            title=title,
                            content=content,
                            folder_id=folder_id,
                            tags=all_tags
                        )
                        results.append({
                            "note_id": note["id"],
                            "title": note["title"],
                            "success": True,
                        })
                    except Exception as e:
                        results.append({"success": False, "error": str(e)})

                success_count = sum(1 for r in results if r.get("success"))
                return {
                    "format": "csv",
                    "total": len(results),
                    "success_count": success_count,
                    "results": results,
                    "success": success_count > 0,
                }
        except UnicodeDecodeError:
            try:
                with open(file_path, 'r', encoding='gbk') as f:
                    reader = csv.DictReader(f)
                    results = []
                    for row in reader:
                        try:
                            title = row.get("title", row.get("标题", "未命名笔记"))
                            content = row.get("content", row.get("内容", ""))
                            note = self.note_manager.create_note(
                                title=title,
                                content=content,
                                folder_id=folder_id,
                                tags=tags or []
                            )
                            results.append({"note_id": note["id"], "title": note["title"], "success": True})
                        except Exception as e:
                            results.append({"success": False, "error": str(e)})
                    success_count = sum(1 for r in results if r.get("success"))
                    return {
                        "format": "csv",
                        "total": len(results),
                        "success_count": success_count,
                        "results": results,
                        "success": success_count > 0,
                    }
            except Exception as e:
                return {"format": "csv", "success": False, "error": str(e)}
        except Exception as e:
            return {"format": "csv", "success": False, "error": str(e)}

    def import_directory(self, dir_path, folder_id=None, tags=None, recursive=False):
        """
        批量导入目录中的文件
        :param dir_path: 目录路径
        :param folder_id: 文件夹ID
        :param tags: 标签列表
        :param recursive: 是否递归导入子目录
        :return: 导入结果汇总
        """
        if not os.path.isdir(dir_path):
            raise NotADirectoryError(f"目录不存在: {dir_path}")

        supported_ext = {'.txt', '.md', '.markdown', '.json', '.csv'}
        results = []
        total = 0
        success_count = 0

        if recursive:
            for root, dirs, files in os.walk(dir_path):
                for filename in files:
                    ext = os.path.splitext(filename)[1].lower()
                    if ext in supported_ext:
                        file_path = os.path.join(root, filename)
                        total += 1
                        try:
                            result = self.import_file(file_path, folder_id, tags)
                            results.append(result)
                            if result.get("success"):
                                success_count += 1
                        except Exception as e:
                            results.append({"filename": filename, "success": False, "error": str(e)})
        else:
            for filename in os.listdir(dir_path):
                ext = os.path.splitext(filename)[1].lower()
                if ext in supported_ext:
                    file_path = os.path.join(dir_path, filename)
                    total += 1
                    try:
                        result = self.import_file(file_path, folder_id, tags)
                        results.append(result)
                        if result.get("success"):
                            success_count += 1
                    except Exception as e:
                        results.append({"filename": filename, "success": False, "error": str(e)})

        return {
            "total": total,
            "success_count": success_count,
            "fail_count": total - success_count,
            "results": results,
            "success": success_count > 0,
        }

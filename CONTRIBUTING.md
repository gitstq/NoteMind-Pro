# 🤝 贡献指南

感谢你对 NoteMind-Pro 的关注！我们欢迎并鼓励社区成员参与贡献，无论是提交代码、报告 Bug，还是提出改进建议。

---

## 📋 目录

- [欢迎贡献](#-欢迎贡献)
- [开发环境搭建](#-开发环境搭建)
- [代码规范](#-代码规范)
- [PR 提交流程](#-pr-提交流程)
- [Issue 模板](#-issue-模板)

---

## 🎉 欢迎贡献

### 贡献方式

你可以通过以下方式为 NoteMind-Pro 做出贡献：

- 🐛 **报告 Bug** — 发现问题请及时提交 Issue
- 💡 **提出建议** — 有新功能想法或改进建议，欢迎讨论
- 📝 **提交代码** — 直接修复 Bug 或开发新功能
- 📖 **完善文档** — 改进文档、补充使用说明、翻译文档
- 🔍 **代码审查** — 参与 PR Review，帮助提升代码质量

### 贡献原则

1. **保持零依赖** — NoteMind-Pro 的核心优势是零依赖，所有核心功能必须仅使用 Python 标准库实现
2. **代码简洁** — 追求清晰易读的代码风格，避免过度设计
3. **向后兼容** — 修改需考虑对现有用户的影响，避免破坏性变更
4. **充分测试** — 提交代码前请确保功能正常，覆盖边界情况

---

## 🔧 开发环境搭建

### 环境要求

| 项目 | 要求 |
|------|------|
| Python | 3.8 或更高版本 |
| Git | 最新稳定版 |
| 编辑器 | 推荐 VS Code / PyCharm |
| 操作系统 | Windows / macOS / Linux |

### 搭建步骤

```bash
# 1. Fork 本仓库到你的 GitHub 账号

# 2. 克隆你 Fork 的仓库
git clone https://github.com/<your-username>/NoteMind-Pro.git
cd NoteMind-Pro

# 3. 添加上游仓库（保持同步）
git remote add upstream https://github.com/gitstq/NoteMind-Pro.git

# 4. 验证运行环境
python --version    # 确认 Python >= 3.8
python main.py help # 验证程序可正常运行
```

### 保持同步

```bash
# 拉取上游最新代码
git fetch upstream
git checkout main
git merge upstream/main
```

---

## 📐 代码规范

### Python 代码风格

遵循 **PEP 8** 编码规范，主要规则如下：

```python
# ✅ 正确示范

# 缩进：使用 4 个空格
def create_note(title, content, tags=None):
    """创建新笔记。

    Args:
        title: 笔记标题
        content: 笔记内容
        tags: 标签列表（可选）

    Returns:
        Note: 创建的笔记对象
    """
    if tags is None:
        tags = []

    note = Note(
        title=title.strip(),
        content=content.strip(),
        tags=tags
    )
    note.save()
    return note


# ❌ 错误示范
def create_note(title,content,tags=None):  # 缺少空格
    note=Note(title=title,content=content)  # 缺少空格
    note.save()
    return note
```

### 命名规范

| 类型 | 规范 | 示例 |
|------|------|------|
| 文件名 | 小写 + 下划线 | `note_manager.py` |
| 类名 | 大驼峰 | `NoteManager` |
| 函数名 | 小写 + 下划线 | `create_note()` |
| 变量名 | 小写 + 下划线 | `note_count` |
| 常量名 | 大写 + 下划线 | `MAX_TAG_LENGTH` |
| 私有属性 | 单下划线前缀 | `_internal_cache` |

### 注释规范

- 所有公开函数和类必须有 **docstring**
- 复杂逻辑处添加 **行内注释** 说明原因
- 注释使用 **中文** 编写（与项目文档语言保持一致）
- 避免无意义的注释（不要注释显而易见的代码）

```python
class TFIDFSearch:
    """TF-IDF 语义搜索引擎。

    使用纯 Python 实现的 TF-IDF 算法，
    用于计算文本相似度并实现语义搜索功能。
    """

    def search(self, query, top_k=10):
        """执行语义搜索。

        Args:
            query: 搜索查询文本
            top_k: 返回的最相似结果数量

        Returns:
            list[SearchResult]: 按相似度排序的搜索结果列表
        """
        # 计算查询向量的 TF-IDF 表示
        query_vector = self._compute_vector(query)
        ...
```

### Git 提交规范

使用 **Conventional Commits** 格式：

```
<type>(<scope>): <subject>

<body>
```

**type 类型：**

| 类型 | 说明 |
|------|------|
| `feat` | 新功能 |
| `fix` | 修复 Bug |
| `docs` | 文档变更 |
| `style` | 代码格式调整（不影响功能） |
| `refactor` | 代码重构（不改变功能） |
| `perf` | 性能优化 |
| `test` | 测试相关 |
| `chore` | 构建/工具链变更 |

**示例：**

```bash
git commit -m "feat(search): 添加 TF-IDF 语义搜索功能"
git commit -m "fix(import): 修复 CSV 导入中文编码问题"
git commit -m "docs(readme): 更新三语言 README 文档"
```

---

## 📤 PR 提交流程

### Step 1: 创建分支

```bash
# 从 main 分支创建新的特性分支
git checkout main
git pull upstream main
git checkout -b feature/your-feature-name

# 或者修复 Bug
git checkout -b fix/bug-description
```

### Step 2: 开发与测试

```bash
# 编写代码...
# 确保所有功能正常运行
python main.py help
python main.py web  # 测试 Web 模式

# 运行自测
python -m pytest tests/  # 如果有测试用例
```

### Step 3: 提交代码

```bash
git add .
git commit -m "feat(module): 简要描述你的更改"
```

### Step 4: 推送并创建 PR

```bash
git push origin feature/your-feature-name
```

然后在 GitHub 上创建 Pull Request。

### PR 描述模板

```markdown
## 变更说明

简要描述本次 PR 的内容和目的。

## 变更类型

- [ ] 新功能 (feat)
- [ ] Bug 修复 (fix)
- [ ] 文档更新 (docs)
- [ ] 代码重构 (refactor)
- [ ] 性能优化 (perf)

## 测试情况

- [ ] 本地测试通过
- [ ] CLI 模式测试通过
- [ ] Web 模式测试通过
- [ ] 新增了测试用例

## 相关 Issue

Closes #<issue-number>

## 备注

其他需要说明的事项。
```

### PR 审查要点

提交 PR 后，维护者将从以下方面进行审查：

1. **代码质量** — 是否符合编码规范，逻辑是否清晰
2. **功能完整性** — 是否完整实现了预期功能
3. **零依赖原则** — 是否引入了新的第三方依赖
4. **向后兼容** — 是否影响现有功能
5. **文档更新** — 是否需要同步更新文档

---

## 📝 Issue 模板

### Bug 报告模板

提交 Bug 时，请使用以下模板：

```markdown
## Bug 描述

清晰简洁地描述你遇到的 Bug。

## 复现步骤

1. 执行 `python main.py ...`
2. 输入 ...
3. 观察到 ...

## 预期行为

描述你期望看到的结果。

## 实际行为

描述实际发生的情况。

## 运行环境

- 操作系统：[如 Ubuntu 22.04 / Windows 11 / macOS 14]
- Python 版本：[如 Python 3.11.0]
- 运行模式：[CLI / Web]
- 浏览器（Web 模式）：[如 Chrome 120]

## 错误日志

```
粘贴完整的错误输出或堆栈跟踪
```

## 截图（可选）

如有必要，附上截图辅助说明。
```

### 功能建议模板

```markdown
## 功能描述

请描述你希望添加的新功能。

## 动机

为什么需要这个功能？它解决了什么问题？

## 建议的实现方式

如果有具体的实现思路，请描述。

## 附加信息

其他有助于理解此建议的信息。
```

### 文档改进模板

```markdown
## 改进内容

描述需要改进的文档部分。

## 当前问题

现有文档存在什么问题或不清楚的地方？

## 建议修改

描述你建议的修改内容。
```

---

## 📌 其他说明

### 行为准则

- 尊重所有贡献者，保持友善和专业的沟通态度
- 接受建设性的批评和建议
- 专注于项目本身，避免无关讨论

### 问题与讨论

- 提交 Issue 前请先搜索，避免重复提交
- 使用中文或英文进行沟通
- 及时回复维护者的 Review 意见

---

感谢你的贡献！每一个 PR、每一个 Issue 都在让 NoteMind-Pro 变得更好。 🎉

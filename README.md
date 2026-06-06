<a href="https://github.com/gitstq/NoteMind-Pro"><img src="https://img.shields.io/badge/🧠-NoteMind--Pro-ff6b6b?style=for-the-badge&logo=brain&logoColor=white" alt="NoteMind-Pro"></a>
<a href="https://github.com/gitstq/NoteMind-Pro/stargazers"><img src="https://img.shields.io/github/stars/gitstq/NoteMind-Pro?style=for-the-badge&logo=github&color=yellow" alt="Stars"></a>
<a href="https://github.com/gitstq/NoteMind-Pro/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License"></a>
<a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
<a href="https://img.shields.io/badge/Dependencies-Zero-success?style=for-the-badge" alt="Zero Dependencies"></a>

# 🧠 NoteMind-Pro

> 轻量级AI知识库笔记引擎 — 零核心依赖 · 本地优先 · 双界面

<details>
<summary>🌐 语言切换 / Language Switch</summary>

**[简体中文](#-简体中文)** | **[繁體中文](#-繁體中文)** | **[English](#english)**
</details>

---

<details>
<summary>🇨🇳 简体中文</summary>

## 🎉 项目介绍

**NoteMind-Pro** 是一款轻量级 AI 知识库笔记引擎，专为追求高效知识管理的用户而设计。灵感来源于 Google NotebookLM，但完全独立自研，拥有独特的差异化优势。

### 核心理念

- **零核心依赖** — 仅使用 Python 标准库，无需 `pip install`，克隆即用
- **本地优先** — 所有数据存储在本地 SQLite 数据库，隐私安全，无需联网
- **双界面** — 同时提供 CLI 终端和 Web 浏览器两种交互方式
- **智能引擎** — 内置 TF-IDF 语义搜索、自动关键词提取、智能摘要生成

### 差异化亮点

与市面上其他笔记工具相比，NoteMind-Pro 的独特之处在于：

| 特性 | NoteMind-Pro | 传统笔记工具 |
|------|-------------|-------------|
| 核心依赖 | **零依赖** | 通常需要多个第三方库 |
| 实现语言 | **纯 Python 标准库** | 多语言混合 |
| 语义搜索 | **TF-IDF 纯 Python 实现** | 依赖外部搜索引擎 |
| 知识图谱 | **自动构建关联网络** | 需要插件或付费功能 |
| 数据存储 | **本地 SQLite** | 云端存储 |
| 部署方式 | **单文件运行** | 复杂安装流程 |

---

## ✨ 核心特性

### 📝 笔记管理
完整的笔记 CRUD 操作，支持 **Markdown 语法**，富文本编辑体验。可创建、编辑、删除、搜索笔记，支持笔记内容的版本管理。

### 🏷️ 智能标签
**自动标签系统**，基于关键词提取自动为笔记生成标签，支持多维度分类和标签筛选，让知识组织更加高效。

### 🔍 TF-IDF 语义搜索
使用纯 Python 实现的 **TF-IDF（词频-逆文档频率）算法**，无需任何第三方 NLP 库。通过计算文本相似度实现智能语义搜索，精准定位所需知识。

### 📊 知识图谱
**自动构建笔记关联网络**，基于标签和内容相似度生成知识图谱，以可视化方式展示笔记之间的关联关系，帮助发现隐藏的知识连接。

### 📂 文件夹管理
**层级化知识组织**，支持多级文件夹结构，像管理文件一样管理你的知识体系，清晰有序。

### 📥 多格式导入
支持 **TXT / Markdown / JSON / CSV** 四种格式的批量导入，轻松迁移已有知识库，无缝衔接现有工作流。

### 🤖 关键词提取
**智能提取文本核心关键词**，基于 TF-IDF 算法自动识别文本中最重要的词汇，辅助快速了解笔记主题。

### 📋 自动摘要
基于句子重要性的 **智能摘要生成**，自动为长篇笔记生成精炼摘要，节省阅读时间，快速把握核心内容。

### 🌐 Web 界面
美观的 **现代化 Web 管理界面**，支持 **深色/浅色模式** 切换，响应式设计适配各种屏幕尺寸，提供流畅的浏览器端操作体验。

### 💻 CLI 终端
**彩色交互式命令行界面**，支持语法高亮、自动补全、快捷操作，为终端爱好者提供高效的操作方式。

### 💾 数据备份
SQLite 数据库 **一键备份导出**，支持数据恢复和迁移，确保知识资产安全无忧。

---

## 🚀 快速开始

### 环境要求

- **Python 3.8+**（无需安装任何第三方库）

### 安装与运行

```bash
# 克隆仓库
git clone https://github.com/gitstq/NoteMind-Pro.git
cd NoteMind-Pro

# 直接运行（零依赖安装）
python main.py                # CLI 模式
python main.py web            # Web 模式（默认端口 8080）
python main.py web --port 3000  # 自定义端口
```

就是这么简单！无需 `pip install`，无需配置环境，克隆后直接运行。

---

## 📖 详细使用指南

### CLI 命令列表

| 命令 | 说明 | 示例 |
|------|------|------|
| `add` | 创建新笔记 | `add --title "学习笔记" --content "内容..."` |
| `edit` | 编辑已有笔记 | `edit --id 1 --content "新内容"` |
| `delete` | 删除笔记 | `delete --id 1` |
| `search` | 搜索笔记 | `search "关键词"` |
| `list` | 列出所有笔记 | `list` 或 `list --tag "标签名"` |
| `tag` | 管理标签 | `tag --add --id 1 --name "标签"` |
| `folder` | 文件夹管理 | `folder --create "项目笔记"` |
| `import` | 导入文件 | `import --file notes.md --format md` |
| `export` | 导出数据 | `export --format json` |
| `graph` | 查看知识图谱 | `graph` |
| `summary` | 生成摘要 | `summary --id 1` |
| `keywords` | 提取关键词 | `keywords --id 1` |
| `backup` | 备份数据库 | `backup` |
| `help` | 显示帮助 | `help` |

### Web 界面使用说明

1. 启动 Web 服务：`python main.py web`
2. 打开浏览器访问：`http://localhost:8080`
3. 在 Web 界面中可以：
   - 📝 创建、编辑、删除笔记
   - 🔍 使用语义搜索查找笔记
   - 📊 查看交互式知识图谱
   - 🏷️ 管理标签和文件夹
   - 🌙 切换深色/浅色主题
   - 📥 批量导入文件

### 导入文件示例

```bash
# 导入 Markdown 文件
python main.py import --file my-notes.md --format md

# 导入文本文件
python main.py import --file readme.txt --format txt

# 批量导入 JSON 数据
python main.py import --file data.json --format json

# 导入 CSV 表格数据
python main.py import --file table.csv --format csv
```

### 搜索与知识图谱

```bash
# TF-IDF 语义搜索
python main.py search "机器学习算法"

# 查看知识图谱（在终端中显示）
python main.py graph

# 提取笔记关键词
python main.py keywords --id 5

# 生成笔记摘要
python main.py summary --id 5
```

---

## 💡 设计思路与迭代规划

### 设计理念

| 理念 | 说明 |
|------|------|
| **本地优先** | 所有数据存储在本地，用户拥有完全的数据控制权 |
| **零依赖** | 仅使用 Python 标准库，降低安装门槛，提升可移植性 |
| **隐私安全** | 不依赖任何云服务，数据不会离开用户设备 |
| **双界面** | CLI 满足效率需求，Web 满足可视化需求 |

### 技术选型原因

- **SQLite**：Python 内置支持，无需额外安装，单文件数据库，便于备份和迁移
- **TF-IDF**：经典且有效的文本相似度算法，纯 Python 实现即可满足中小规模知识库需求
- **Markdown**：轻量级标记语言，适合知识管理场景，广泛兼容各类平台

### 后续迭代计划

- [ ] **AI 对话集成** — 接入本地大语言模型，实现与知识库的智能对话
- [ ] **插件系统** — 开放插件接口，支持社区扩展功能
- [ ] **多用户支持** — 增加用户认证和权限管理
- [ ] **全文索引优化** — 引入更高效的搜索引擎，支持大规模知识库
- [ ] **移动端适配** — 优化 Web 界面移动端体验
- [ ] **数据同步** — 支持多设备间的数据同步方案

---

## 📦 打包与部署指南

### 本地运行

无需打包，直接运行即可：

```bash
python main.py
```

### 部署到服务器

#### 使用 systemd（推荐）

```ini
# /etc/systemd/system/notemind.service
[Unit]
Description=NoteMind-Pro Web Service
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/NoteMind-Pro
ExecStart=/usr/bin/python3 /opt/NoteMind-Pro/main.py web --port 8080
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable notemind
sudo systemctl start notemind
```

#### 使用 Nginx 反向代理

```nginx
server {
    listen 80;
    server_name notes.example.com;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 环境要求

| 项目 | 最低要求 |
|------|---------|
| Python | 3.8+ |
| 操作系统 | Windows / macOS / Linux |
| 磁盘空间 | < 10 MB |
| 内存 | < 50 MB |

---

## 🤝 贡献指南

我们欢迎任何形式的贡献！无论是提交 Bug 报告、改进建议，还是直接提交代码。

### 贡献流程

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature`
3. 提交更改：`git commit -m 'Add some feature'`
4. 推送分支：`git push origin feature/your-feature`
5. 提交 **Pull Request**

详细的贡献指南请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)。

### Issue 反馈规则

- 使用中文或英文提交 Issue
- 清晰描述问题或建议
- 附上复现步骤（针对 Bug）
- 附上运行环境和日志信息

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

```
MIT License

Copyright (c) 2024 NoteMind-Pro Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

**⭐ 如果这个项目对你有帮助，请给一个 Star！你的支持是我们持续改进的动力。**

</details>

---

<details>
<summary>🇭🇰 繁體中文</summary>

## 🎉 專案介紹

**NoteMind-Pro** 是一款輕量級 AI 知識庫筆記引擎，專為追求高效知識管理的使用者而設計。靈感來源於 Google NotebookLM，但完全獨立自研，擁有獨特的差異化優勢。

### 核心理念

- **零核心依賴** — 僅使用 Python 標準庫，無需 `pip install`，克隆即用
- **本地優先** — 所有資料儲存在本地 SQLite 資料庫，隱私安全，無需聯網
- **雙介面** — 同時提供 CLI 終端和 Web 瀏覽器兩種互動方式
- **智慧引擎** — 內建 TF-IDF 語意搜尋、自動關鍵詞提取、智慧摘要生成

### 差異化亮點

與市面上其他筆記工具相比，NoteMind-Pro 的獨特之處在於：

| 特性 | NoteMind-Pro | 傳統筆記工具 |
|------|-------------|-------------|
| 核心依賴 | **零依賴** | 通常需要多個第三方函式庫 |
| 實作語言 | **純 Python 標準庫** | 多語言混合 |
| 語意搜尋 | **TF-IDF 純 Python 實作** | 依賴外部搜尋引擎 |
| 知識圖譜 | **自動建構關聯網路** | 需要外掛或付費功能 |
| 資料儲存 | **本地 SQLite** | 雲端儲存 |
| 部署方式 | **單檔案執行** | 複雜安裝流程 |

---

## ✨ 核心特性

### 📝 筆記管理
完整的筆記 CRUD 操作，支援 **Markdown 語法**，富文本編輯體驗。可建立、編輯、刪除、搜尋筆記，支援筆記內容的版本管理。

### 🏷️ 智慧標籤
**自動標籤系統**，基於關鍵詞提取自動為筆記生成標籤，支援多維度分類和標籤篩選，讓知識組織更加高效。

### 🔍 TF-IDF 語意搜尋
使用純 Python 實作的 **TF-IDF（詞頻-逆文件頻率）演算法**，無需任何第三方 NLP 函式庫。透過計算文本相似度實現智慧語意搜尋，精準定位所需知識。

### 📊 知識圖譜
**自動建構筆記關聯網路**，基於標籤和內容相似度生成知識圖譜，以視覺化方式展示筆記之間的關聯關係，幫助發現隱藏的知識連接。

### 📂 資料夾管理
**層級化知識組織**，支援多級資料夾結構，像管理檔案一樣管理你的知識體系，清晰有序。

### 📥 多格式匯入
支援 **TXT / Markdown / JSON / CSV** 四種格式的批次匯入，輕鬆遷移已有知識庫，無縫銜接現有工作流程。

### 🤖 關鍵詞提取
**智慧提取文本核心關鍵詞**，基於 TF-IDF 演算法自動識別文本中最重要的詞彙，輔助快速了解筆記主題。

### 📋 自動摘要
基於句子重要性的 **智慧摘要生成**，自動為長篇筆記生成精鍊摘要，節省閱讀時間，快速把握核心內容。

### 🌐 Web 介面
美觀的 **現代化 Web 管理介面**，支援 **深色/淺色模式** 切換，響應式設計適配各種螢幕尺寸，提供流暢的瀏覽器端操作體驗。

### 💻 CLI 終端
**彩色互動式命令列介面**，支援語法高亮、自動補全、快捷操作，為終端愛好者提供高效的操作方式。

### 💾 資料備份
SQLite 資料庫 **一鍵備份匯出**，支援資料恢復和遷移，確保知識資產安全無憂。

---

## 🚀 快速開始

### 環境要求

- **Python 3.8+**（無需安裝任何第三方函式庫）

### 安裝與執行

```bash
# 克隆倉庫
git clone https://github.com/gitstq/NoteMind-Pro.git
cd NoteMind-Pro

# 直接執行（零依賴安裝）
python main.py                # CLI 模式
python main.py web            # Web 模式（預設連接埠 8080）
python main.py web --port 3000  # 自訂連接埠
```

就是這麼簡單！無需 `pip install`，無需配置環境，克隆後直接執行。

---

## 📖 詳細使用指南

### CLI 命令列表

| 命令 | 說明 | 範例 |
|------|------|------|
| `add` | 建立新筆記 | `add --title "學習筆記" --content "內容..."` |
| `edit` | 編輯已有筆記 | `edit --id 1 --content "新內容"` |
| `delete` | 刪除筆記 | `delete --id 1` |
| `search` | 搜尋筆記 | `search "關鍵詞"` |
| `list` | 列出所有筆記 | `list` 或 `list --tag "標籤名"` |
| `tag` | 管理標籤 | `tag --add --id 1 --name "標籤"` |
| `folder` | 資料夾管理 | `folder --create "專案筆記"` |
| `import` | 匯入檔案 | `import --file notes.md --format md` |
| `export` | 匯出資料 | `export --format json` |
| `graph` | 查看知識圖譜 | `graph` |
| `summary` | 生成摘要 | `summary --id 1` |
| `keywords` | 提取關鍵詞 | `keywords --id 1` |
| `backup` | 備份資料庫 | `backup` |
| `help` | 顯示幫助 | `help` |

### Web 介面使用說明

1. 啟動 Web 服務：`python main.py web`
2. 開啟瀏覽器訪問：`http://localhost:8080`
3. 在 Web 介面中可以：
   - 📝 建立、編輯、刪除筆記
   - 🔍 使用語意搜尋查找筆記
   - 📊 查看互動式知識圖譜
   - 🏷️ 管理標籤和資料夾
   - 🌙 切換深色/淺色主題
   - 📥 批次匯入檔案

### 匯入檔案範例

```bash
# 匯入 Markdown 檔案
python main.py import --file my-notes.md --format md

# 匯入文字檔案
python main.py import --file readme.txt --format txt

# 批次匯入 JSON 資料
python main.py import --file data.json --format json

# 匯入 CSV 表格資料
python main.py import --file table.csv --format csv
```

### 搜尋與知識圖譜

```bash
# TF-IDF 語意搜尋
python main.py search "機器學習演算法"

# 查看知識圖譜（在終端中顯示）
python main.py graph

# 提取筆記關鍵詞
python main.py keywords --id 5

# 生成筆記摘要
python main.py summary --id 5
```

---

## 💡 設計思路與迭代規劃

### 設計理念

| 理念 | 說明 |
|------|------|
| **本地優先** | 所有資料儲存在本地，使用者擁有完全的資料控制權 |
| **零依賴** | 僅使用 Python 標準庫，降低安裝門檻，提升可攜性 |
| **隱私安全** | 不依賴任何雲端服務，資料不會離開使用者裝置 |
| **雙介面** | CLI 滿足效率需求，Web 滿足視覺化需求 |

### 技術選型原因

- **SQLite**：Python 內建支援，無需額外安裝，單檔案資料庫，便於備份和遷移
- **TF-IDF**：經典且有效的文本相似度演算法，純 Python 實作即可滿足中小規模知識庫需求
- **Markdown**：輕量級標記語言，適合知識管理場景，廣泛相容各類平台

### 後續迭代計畫

- [ ] **AI 對話整合** — 接入本地大語言模型，實現與知識庫的智慧對話
- [ ] **外掛系統** — 開放外掛介面，支援社群擴展功能
- [ ] **多使用者支援** — 增加使用者認證和權限管理
- [ ] **全文索引最佳化** — 引入更高效的搜尋引擎，支援大規模知識庫
- [ ] **行動端適配** — 最佳化 Web 介面行動端體驗
- [ ] **資料同步** — 支援多裝置間的資料同步方案

---

## 📦 打包與部署指南

### 本地執行

無需打包，直接執行即可：

```bash
python main.py
```

### 部署到伺服器

#### 使用 systemd（推薦）

```ini
# /etc/systemd/system/notemind.service
[Unit]
Description=NoteMind-Pro Web Service
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/NoteMind-Pro
ExecStart=/usr/bin/python3 /opt/NoteMind-Pro/main.py web --port 8080
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable notemind
sudo systemctl start notemind
```

#### 使用 Nginx 反向代理

```nginx
server {
    listen 80;
    server_name notes.example.com;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 環境要求

| 項目 | 最低要求 |
|------|---------|
| Python | 3.8+ |
| 作業系統 | Windows / macOS / Linux |
| 磁碟空間 | < 10 MB |
| 記憶體 | < 50 MB |

---

## 🤝 貢獻指南

我們歡迎任何形式的貢獻！無論是提交 Bug 回報、改進建議，還是直接提交程式碼。

### 貢獻流程

1. **Fork** 本倉庫
2. 建立特性分支：`git checkout -b feature/your-feature`
3. 提交變更：`git commit -m 'Add some feature'`
4. 推送分支：`git push origin feature/your-feature`
5. 提交 **Pull Request**

詳細的貢獻指南請參閱 [CONTRIBUTING.md](CONTRIBUTING.md)。

### Issue 回報規則

- 使用中文或英文提交 Issue
- 清晰描述問題或建議
- 附上重現步驟（針對 Bug）
- 附上執行環境和日誌資訊

---

## 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

```
MIT License

Copyright (c) 2024 NoteMind-Pro Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

**⭐ 如果這個專案對你有幫助，請給一個 Star！你的支持是我們持續改進的動力。**

</details>

---

<details>
<summary>🇬🇧 English</summary>

## 🎉 Introduction

**NoteMind-Pro** is a lightweight AI-powered knowledge base note engine, designed for users who pursue efficient knowledge management. Inspired by Google NotebookLM, but fully independently developed with unique differentiating advantages.

### Core Philosophy

- **Zero Core Dependencies** — Uses only the Python standard library, no `pip install` required, clone and run
- **Local-First** — All data stored in a local SQLite database, privacy-safe, no internet required
- **Dual Interface** — Provides both CLI terminal and Web browser interaction modes
- **Intelligent Engine** — Built-in TF-IDF semantic search, automatic keyword extraction, and smart summary generation

### What Makes Us Different

Compared to other note-taking tools on the market, NoteMind-Pro stands out with:

| Feature | NoteMind-Pro | Traditional Note Tools |
|---------|-------------|----------------------|
| Core Dependencies | **Zero dependencies** | Typically requires multiple third-party libraries |
| Implementation | **Pure Python standard library** | Mixed-language implementations |
| Semantic Search | **TF-IDF in pure Python** | Relies on external search engines |
| Knowledge Graph | **Auto-built association network** | Requires plugins or premium features |
| Data Storage | **Local SQLite** | Cloud storage |
| Deployment | **Single-file execution** | Complex installation process |

---

## ✨ Core Features

### 📝 Note Management
Complete CRUD operations for notes with **Markdown syntax** support and rich text editing experience. Create, edit, delete, and search notes with version management capabilities.

### 🏷️ Smart Tags
**Automatic tagging system** that generates tags for notes based on keyword extraction. Supports multi-dimensional classification and tag filtering for more efficient knowledge organization.

### 🔍 TF-IDF Semantic Search
Implemented in pure Python using the **TF-IDF (Term Frequency-Inverse Document Frequency) algorithm**, without any third-party NLP libraries. Calculates text similarity for intelligent semantic search, precisely locating the knowledge you need.

### 📊 Knowledge Graph
**Automatically builds note association networks** based on tags and content similarity. Visualizes relationships between notes, helping you discover hidden knowledge connections.

### 📂 Folder Management
**Hierarchical knowledge organization** with multi-level folder structures. Manage your knowledge system just like you manage files — clean and orderly.

### 📥 Multi-Format Import
Supports batch import from **TXT / Markdown / JSON / CSV** formats. Easily migrate existing knowledge bases and seamlessly integrate with your current workflow.

### 🤖 Keyword Extraction
**Intelligently extracts core keywords** from text using the TF-IDF algorithm. Automatically identifies the most important terms in your notes, helping you quickly grasp the topic.

### 📋 Auto Summary
**Smart summary generation** based on sentence importance. Automatically generates concise summaries for lengthy notes, saving reading time and helping you grasp core content quickly.

### 🌐 Web Interface
A beautiful **modern web management interface** with **dark/light mode** toggle. Responsive design adapts to all screen sizes, providing a smooth browser-based experience.

### 💻 CLI Terminal
A **colorful interactive command-line interface** with syntax highlighting, auto-completion, and quick actions. An efficient operation method for terminal enthusiasts.

### 💾 Data Backup
**One-click backup and export** of the SQLite database. Supports data recovery and migration, ensuring your knowledge assets are always safe.

---

## 🚀 Quick Start

### Requirements

- **Python 3.8+** (no third-party libraries needed)

### Installation & Running

```bash
# Clone the repository
git clone https://github.com/gitstq/NoteMind-Pro.git
cd NoteMind-Pro

# Run directly (zero dependency installation)
python main.py                # CLI mode
python main.py web            # Web mode (default port 8080)
python main.py web --port 3000  # Custom port
```

It's that simple! No `pip install`, no environment configuration — just clone and run.

---

## 📖 Detailed Usage Guide

### CLI Command Reference

| Command | Description | Example |
|---------|-------------|---------|
| `add` | Create a new note | `add --title "Study Notes" --content "Content..."` |
| `edit` | Edit an existing note | `edit --id 1 --content "New content"` |
| `delete` | Delete a note | `delete --id 1` |
| `search` | Search notes | `search "keyword"` |
| `list` | List all notes | `list` or `list --tag "tag-name"` |
| `tag` | Manage tags | `tag --add --id 1 --name "tag"` |
| `folder` | Folder management | `folder --create "Project Notes"` |
| `import` | Import files | `import --file notes.md --format md` |
| `export` | Export data | `export --format json` |
| `graph` | View knowledge graph | `graph` |
| `summary` | Generate summary | `summary --id 1` |
| `keywords` | Extract keywords | `keywords --id 1` |
| `backup` | Backup database | `backup` |
| `help` | Show help | `help` |

### Web Interface Guide

1. Start the web service: `python main.py web`
2. Open your browser and visit: `http://localhost:8080`
3. In the web interface, you can:
   - 📝 Create, edit, and delete notes
   - 🔍 Use semantic search to find notes
   - 📊 View the interactive knowledge graph
   - 🏷️ Manage tags and folders
   - 🌙 Toggle dark/light theme
   - 📥 Batch import files

### Import File Examples

```bash
# Import a Markdown file
python main.py import --file my-notes.md --format md

# Import a text file
python main.py import --file readme.txt --format txt

# Batch import JSON data
python main.py import --file data.json --format json

# Import CSV table data
python main.py import --file table.csv --format csv
```

### Search & Knowledge Graph

```bash
# TF-IDF semantic search
python main.py search "machine learning algorithms"

# View knowledge graph (displayed in terminal)
python main.py graph

# Extract note keywords
python main.py keywords --id 5

# Generate note summary
python main.py summary --id 5
```

---

## 💡 Design Philosophy & Roadmap

### Design Principles

| Principle | Description |
|-----------|-------------|
| **Local-First** | All data stored locally; users retain full data ownership |
| **Zero Dependencies** | Uses only the Python standard library, lowering the barrier to entry and improving portability |
| **Privacy & Security** | No reliance on cloud services; data never leaves your device |
| **Dual Interface** | CLI for efficiency, Web for visualization |

### Technical Choices

- **SQLite**: Built-in Python support, no extra installation needed, single-file database for easy backup and migration
- **TF-IDF**: A classic and effective text similarity algorithm; a pure Python implementation is sufficient for small-to-medium knowledge bases
- **Markdown**: A lightweight markup language ideal for knowledge management, widely compatible across platforms

### Future Roadmap

- [ ] **AI Chat Integration** — Connect with local LLMs for intelligent conversations with your knowledge base
- [ ] **Plugin System** — Open plugin interfaces for community-driven feature extensions
- [ ] **Multi-User Support** — Add user authentication and permission management
- [ ] **Full-Text Index Optimization** — Introduce a more efficient search engine for large-scale knowledge bases
- [ ] **Mobile Optimization** — Improve the web interface for mobile devices
- [ ] **Data Sync** — Support data synchronization across multiple devices

---

## 📦 Packaging & Deployment Guide

### Local Running

No packaging needed — just run directly:

```bash
python main.py
```

### Deploy to a Server

#### Using systemd (Recommended)

```ini
# /etc/systemd/system/notemind.service
[Unit]
Description=NoteMind-Pro Web Service
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/NoteMind-Pro
ExecStart=/usr/bin/python3 /opt/NoteMind-Pro/main.py web --port 8080
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable notemind
sudo systemctl start notemind
```

#### Using Nginx Reverse Proxy

```nginx
server {
    listen 80;
    server_name notes.example.com;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Requirements

| Item | Minimum Requirement |
|------|-------------------|
| Python | 3.8+ |
| Operating System | Windows / macOS / Linux |
| Disk Space | < 10 MB |
| Memory | < 50 MB |

---

## 🤝 Contributing

We welcome contributions of all forms! Whether it's submitting bug reports, improvement suggestions, or directly submitting code.

### Contribution Workflow

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add some feature'`
4. Push the branch: `git push origin feature/your-feature`
5. Submit a **Pull Request**

For detailed contribution guidelines, please refer to [CONTRIBUTING.md](CONTRIBUTING.md).

### Issue Reporting Guidelines

- Submit issues in Chinese or English
- Clearly describe the problem or suggestion
- Include reproduction steps (for bugs)
- Include your runtime environment and log output

---

## 📄 License

This project is open-sourced under the [MIT License](LICENSE).

```
MIT License

Copyright (c) 2024 NoteMind-Pro Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

**⭐ If you find this project helpful, please give it a Star! Your support drives our continuous improvement.**

</details>

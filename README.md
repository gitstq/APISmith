<div align="center">

# 🔧 APISmith

**AI驱动的API设计与Mock一体化CLI工具**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-orange)](.)
[![Version](https://img.shields.io/badge/Version-1.0.0-brightgreen)](.)

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

<a name="简体中文"></a>
## 🇨🇳 简体中文

### 🎉 项目介绍

APISmith 是一款**零依赖**、**轻量级**的API设计与Mock一体化CLI工具。它帮助开发者快速创建API原型、生成Mock数据、自动导出OpenAPI规范，无需编写任何后端代码即可开始前端开发。

**灵感来源**：在前后端分离开发中，前端开发者经常需要等待后端API完成后才能开始工作。APISmith 让你可以在几秒钟内创建完整的Mock API，加速开发流程。

**自研差异化亮点**：
- ✅ 纯Python标准库实现，**零外部依赖**
- ✅ 内置**智能Mock数据生成器**，支持多种数据模板
- ✅ 一键生成**OpenAPI 3.0**规范文档
- ✅ 内置**Mock服务器**，支持CORS跨域
- ✅ 支持**路径参数**和**查询参数**
- ✅ 配置**导入/导出**，便于团队协作

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🚀 **零依赖** | 仅使用Python标准库，无需pip安装任何包 |
| 🎨 **智能Mock** | 内置用户、产品、订单、文章等数据模板 |
| 📄 **OpenAPI生成** | 自动生成符合OpenAPI 3.0规范的文档 |
| 🌐 **内置服务器** | 一键启动Mock服务器，支持CORS |
| 🔧 **灵活配置** | YAML/JSON配置，支持导入导出 |
| 📦 **轻量级** | 单文件实现，易于部署和分发 |

### 🚀 快速开始

#### 环境要求
- Python 3.8 或更高版本

#### 安装

```bash
# 方式1：直接下载使用
curl -O https://raw.githubusercontent.com/gitstq/APISmith/main/apismit.py
python3 apismit.py --version

# 方式2：通过pip安装
pip install apismit
```

#### 基本使用

```bash
# 1. 初始化项目
apismit init --name "我的API" --description "用户管理系统API"

# 2. 添加端点
apismit add --method GET --path /users --template user --count 5
apismit add --method POST --path /users --status 201
apismit add --method GET --path /users/:id --template user

# 3. 查看所有端点
apismit list

# 4. 启动Mock服务器
apismit serve --port 3000

# 5. 生成OpenAPI文档
apismit generate --output api.yaml
```

### 📖 详细使用指南

#### 可用的Mock模板

```bash
# 查看所有模板
apismit template
```

| 模板 | 字段 |
|------|------|
| `user` | id, username, email, name, avatar, created_at |
| `product` | id, name, description, price, category, stock, rating |
| `order` | id, user_id, items, total, status, created_at |
| `post` | id, title, content, author, tags, views, likes |

#### 自定义响应数据

```bash
apismit add --method GET --path /health \
  --response '{"status": "ok", "timestamp": "2025-01-01T00:00:00Z"}'
```

#### 测试端点

```bash
apismit test --method GET --path /users
```

#### 配置管理

```bash
# 查看配置
apismit config

# 修改配置
apismit config --key settings.delay --value 100
```

#### 导入导出

```bash
# 导出配置
apismit export --file my-api.json

# 导入配置
apismit import my-api.json
```

### 💡 设计思路与迭代规划

**技术选型原因**：
- 使用Python标准库确保**零依赖**，降低使用门槛
- 内置HTTP服务器避免外部依赖（如Flask/FastAPI）
- 模板化Mock数据减少重复工作

**后续功能迭代计划**：
- [ ] AI智能生成API端点（基于自然语言描述）
- [ ] 支持更多数据类型和复杂嵌套结构
- [ ] Web UI可视化编辑器
- [ ] 请求验证和Schema校验
- [ ] 性能测试模式

### 📦 打包与部署

```bash
# 打包为可执行文件
pip install pyinstaller
pyinstaller --onefile apismit.py

# 或使用nuitka
pip install nuitka
python -m nuitka --onefile apismit.py
```

### 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

### 📄 开源协议

本项目采用 [MIT](LICENSE) 协议开源。

---

<a name="繁體中文"></a>
## 🇹
## 🇹🇼 繁體中文

### 🎉 專案介紹

APISmith 是一款**零依賴**、**輕量級**的API設計與Mock一體化CLI工具。它幫助開發者快速建立API原型、生成Mock資料、自動匯出OpenAPI規範，無需編寫任何後端程式碼即可開始前端開發。

**靈感來源**：在前後端分離開發中，前端開發者經常需要等待後端API完成後才能開始工作。APISmith 讓你可以在幾秒鐘內建立完整的Mock API，加速開發流程。

**自研差異化亮點**：
- ✅ 純Python標準庫實現，**零外部依賴**
- ✅ 內建**智慧Mock資料生成器**，支援多種資料模板
- ✅ 一鍵生成**OpenAPI 3.0**規範文檔
- ✅ 內建**Mock伺服器**，支援CORS跨域
- ✅ 支援**路徑參數**和**查詢參數**
- ✅ 設定**匯入/匯出**，便於團隊協作

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🚀 **零依賴** | 僅使用Python標準庫，無需pip安裝任何包 |
| 🎨 **智慧Mock** | 內建使用者、產品、訂單、文章等資料模板 |
| 📄 **OpenAPI生成** | 自動生成符合OpenAPI 3.0規範的文檔 |
| 🌐 **內建伺服器** | 一鍵啟動Mock伺服器，支援CORS |
| 🔧 **靈活設定** | YAML/JSON設定，支援匯入匯出 |
| 📦 **輕量級** | 單檔案實現，易於部署和分發 |

### 🚀 快速開始

#### 環境要求
- Python 3.8 或更高版本

#### 安裝

```bash
# 方式1：直接下載使用
curl -O https://raw.githubusercontent.com/gitstq/APISmith/main/apismit.py
python3 apismit.py --version

# 方式2：通過pip安裝
pip install apismit
```

#### 基本使用

```bash
# 1. 初始化專案
apismit init --name "我的API" --description "使用者管理系統API"

# 2. 新增端點
apismit add --method GET --path /users --template user --count 5
apismit add --method POST --path /users --status 201
apismit add --method GET --path /users/:id --template user

# 3. 查看所有端點
apismit list

# 4. 啟動Mock伺服器
apismit serve --port 3000

# 5. 生成OpenAPI文檔
apismit generate --output api.yaml
```

### 📖 詳細使用指南

#### 可用的Mock模板

```bash
# 查看所有模板
apismit template
```

| 模板 | 欄位 |
|------|------|
| `user` | id, username, email, name, avatar, created_at |
| `product` | id, name, description, price, category, stock, rating |
| `order` | id, user_id, items, total, status, created_at |
| `post` | id, title, content, author, tags, views, likes |

#### 自訂回應資料

```bash
apismit add --method GET --path /health \
  --response '{"status": "ok", "timestamp": "2025-01-01T00:00:00Z"}'
```

#### 測試端點

```bash
apismit test --method GET --path /users
```

#### 設定管理

```bash
# 查看設定
apismit config

# 修改設定
apismit config --key settings.delay --value 100
```

#### 匯入匯出

```bash
# 匯出設定
apismit export --file my-api.json

# 匯入設定
apismit import my-api.json
```

### 💡 設計思路與迭代規劃

**技術選型原因**：
- 使用Python標準庫確保**零依賴**，降低使用門檻
- 內建HTTP伺服器避免外部依賴（如Flask/FastAPI）
- 模板化Mock資料減少重複工作

**後續功能迭代計劃**：
- [ ] AI智慧生成API端點（基於自然語言描述）
- [ ] 支援更多資料類型和複雜嵌套結構
- [ ] Web UI可視化編輯器
- [ ] 請求驗證和Schema校驗
- [ ] 效能測試模式

### 📦 打包與部署

```bash
# 打包為可執行檔案
pip install pyinstaller
pyinstaller --onefile apismit.py

# 或使用nuitka
pip install nuitka
python -m nuitka --onefile apismit.py
```

### 🤝 貢獻指南

歡迎提交 Issue 和 Pull Request！

1. Fork 本倉庫
2. 建立功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送分支 (`git push origin feature/AmazingFeature`)
5. 建立 Pull Request

### 📄 開源協議

本專案採用 [MIT](LICENSE) 協議開源。

---

<a name="english"></a>
## 🇺🇸 English

### 🎉 Project Introduction

APISmith is a **zero-dependency**, **lightweight** API Design & Mock一体化CLI tool. It helps developers quickly create API prototypes, generate mock data, and automatically export OpenAPI specifications without writing any backend code.

**Inspiration**: In front-end and back-end separated development, front-end developers often have to wait for the backend API to be completed before starting work. APISmith lets you create a complete Mock API in seconds, accelerating the development process.

**Self-developed Differentiated Highlights**:
- ✅ Pure Python standard library implementation, **zero external dependencies**
- ✅ Built-in **Smart Mock Data Generator** with multiple data templates
- ✅ One-click **OpenAPI 3.0** specification document generation
- ✅ Built-in **Mock Server** with CORS support
- ✅ Supports **path parameters** and **query parameters**
- ✅ Configuration **import/export** for easy team collaboration

### ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🚀 **Zero Dependencies** | Uses only Python standard library, no pip install needed |
| 🎨 **Smart Mock** | Built-in user, product, order, article data templates |
| 📄 **OpenAPI Generation** | Auto-generate OpenAPI 3.0 compliant documentation |
| 🌐 **Built-in Server** | One-click Mock server startup with CORS support |
| 🔧 **Flexible Config** | YAML/JSON config with import/export support |
| 📦 **Lightweight** | Single file implementation, easy to deploy |

### 🚀 Quick Start

#### Requirements
- Python 3.8 or higher

#### Installation

```bash
# Method 1: Direct download
curl -O https://raw.githubusercontent.com/gitstq/APISmith/main/apismit.py
python3 apismit.py --version

# Method 2: Install via pip
pip install apismit
```

#### Basic Usage

```bash
# 1. Initialize project
apismit init --name "My API" --description "User Management API"

# 2. Add endpoints
apismit add --method GET --path /users --template user --count 5
apismit add --method POST --path /users --status 201
apismit add --method GET --path /users/:id --template user

# 3. List all endpoints
apismit list

# 4. Start Mock server
apismit serve --port 3000

# 5. Generate OpenAPI docs
apismit generate --output api.yaml
```

### 📖 Detailed Usage Guide

#### Available Mock Templates

```bash
# List all templates
apismit template
```

| Template | Fields |
|----------|--------|
| `user` | id, username, email, name, avatar, created_at |
| `product` | id, name, description, price, category, stock, rating |
| `order` | id, user_id, items, total, status, created_at |
| `post` | id, title, content, author, tags, views, likes |

#### Custom Response Data

```bash
apismit add --method GET --path /health \
  --response '{"status": "ok", "timestamp": "2025-01-01T00:00:00Z"}'
```

#### Test Endpoints

```bash
apismit test --method GET --path /users
```

#### Config Management

```bash
# View config
apismit config

# Modify config
apismit config --key settings.delay --value 100
```

#### Import/Export

```bash
# Export config
apismit export --file my-api.json

# Import config
apismit import my-api.json
```

### 💡 Design Philosophy & Roadmap

**Technical Choices**:
- Python standard library ensures **zero dependencies**, lowering the barrier to use
- Built-in HTTP server avoids external dependencies (like Flask/FastAPI)
- Template-based mock data reduces repetitive work

**Future Roadmap**:
- [ ] AI-powered API endpoint generation (from natural language descriptions)
- [ ] Support for more data types and complex nested structures
- [ ] Web UI visual editor
- [ ] Request validation and schema checking
- [ ] Performance testing mode

### 📦 Packaging & Deployment

```bash
# Package as executable
pip install pyinstaller
pyinstaller --onefile apismit.py

# Or use nuitka
pip install nuitka
python -m nuitka --onefile apismit.py
```

### 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push branch (`git push origin feature/AmazingFeature`)
5. Create Pull Request

### 📄 License

This project is open source under the [MIT](LICENSE) license.

# AI法律助手（智能体）

## 项目简介

AI法律助手是一个面向全人群的AI法律全能助手，提供"查询-咨询-文书-审核-工具"一站式AI法律服务。基于大语言模型和向量数据库技术，实现智能法律问答、专业文书生成、合规审核等功能，帮助用户快速获取法律知识和解决方案。

## 技术栈

### 后端技术栈
- **Python 3.8+** - 核心开发语言
- **FastAPI** - 高性能Web框架
- **SQLite** - 默认数据库（可切换MySQL）
- **SQLAlchemy** - ORM框架
- **Pydantic** - 数据验证和序列化
- **ChromaDB** - 向量数据库，用于法律知识检索
- **JWT** - 身份认证
- **Uvicorn** - ASGI服务器

### 前端技术栈
- **Vue 3** - 渐进式JavaScript框架
- **Vant** - 移动端Vue组件库
- **Axios** - HTTP客户端
- **Pinia** - 状态管理
- **Vue Router** - 路由管理
- **Vite** - 构建工具

### 部署技术栈
- **Docker** - 容器化部署
- **Docker Compose** - 多容器编排
- **Nginx** - 反向代理和静态文件服务

## 核心功能模块

### 1. AI智能对话 💬
- **多轮对话**：支持上下文记忆的连续对话
- **自然语言交互**：理解复杂的法律问题表述
- **场景化咨询**：覆盖劳动、婚姻、借贷、交通等多个法律领域
- **即时响应**：秒级回复，24小时在线服务

**主要功能：**
- 智能问答和法律咨询
- 基于向量检索的精准回答
- 对话历史记录保存
- 支持热门场景快速咨询

### 2. 法律知识查询 📚
- **法条查询**：快速检索相关法律条文
- **典型案例**：查看类似案例的判决结果
- **法律常识**：了解基础法律知识

**主要功能：**
- 按类别浏览法律知识
- 全文搜索法律条文
- 收藏常用法律知识
- 知识分类展示

### 3. 智能法律咨询 💡
- **全场景咨询**：支持各类法律问题咨询
- **深度分析**：提供详细的法律分析和建议
- **结果展示**：清晰的咨询结果页面

**主要功能：**
- 分类选择（劳动、婚姻、借贷、交通等）
- 问题提交和咨询
- 咨询结果详情展示
- 咨询历史记录

### 4. 法律文书服务 📝
- **文书模板库**：提供多种常用法律文书模板
  - 借款合同
  - 劳动合同
  - 房屋租赁合同
  - 离婚协议书
  - 授权委托书

- **智能文书生成**：
  - 基于模板快速生成文书
  - 自定义内容输入
  - 自动填充关键字段

- **文书优化功能**：
  - 智能分析文书内容
  - 识别缺失要素
  - 提供三级优化建议（重要、优化、提升）
  - 自动应用优化建议

- **文书管理**：
  - 查看文书详情
  - 下载文书文件
  - 删除文书
  - 文书状态跟踪

### 5. 合规审核服务 ✅
- **合同审核**：
  - 上传合同文件或输入合同内容
  - 智能识别合同风险
  - 提供风险等级分类（高/中/低）
  - 给出修改建议和法律依据

- **制度审核**：
  - 企业制度合规性检查
  - 识别制度中的法律风险
  - 提供改进建议

- **审核详情**：
  - 完整的风险统计
  - 详细的风险分析报告
  - 每个风险的具体位置和建议
  - 适用法律条文引用

### 6. 辅助工具集合 🔧
- **法律计算器**：
  - **利息计算**：根据本金、利率、天数计算利息
  - **劳动补偿计算**：根据工资和工作年限计算经济补偿金
  - **交通事故赔偿计算**：根据医疗费、误工费、残疾等级计算赔偿金额

- **法律日历**：
  - 重要日期提醒（诉讼时效、仲裁时效等）
  - 自定义事件提醒
  - 事件列表管理

- **收藏管理**：
  - 收藏法律知识、文书等内容
  - 分类管理收藏
  - 删除收藏

## 项目结构

```
AILegalAgent/
├── backend/                    # 后端项目
│   ├── app/                   # 应用主目录
│   │   ├── api/               # API路由
│   │   │   ├── auth.py       # 认证相关接口
│   │   │   ├── chat.py       # AI对话接口
│   │   │   ├── knowledge.py  # 法律知识接口
│   │   │   ├── consultation.py # 法律咨询接口
│   │   │   ├── document.py   # 法律文书接口
│   │   │   ├── compliance.py # 合规审核接口
│   │   │   └── tools.py      # 辅助工具接口
│   │   ├── models/            # 数据模型
│   │   │   ├── user.py       # 用户模型
│   │   │   ├── chat.py       # 聊天模型
│   │   │   ├── knowledge.py  # 法律知识模型
│   │   │   ├── consultation.py # 咨询模型
│   │   │   ├── document.py   # 文书模型
│   │   │   ├── compliance.py # 合规模型
│   │   │   └── favorite.py   # 收藏模型
│   │   ├── schemas/           # Pydantic模式
│   │   │   ├── auth.py
│   │   │   ├── chat.py
│   │   │   ├── knowledge.py
│   │   │   ├── consultation.py
│   │   │   ├── document.py
│   │   │   ├── compliance.py
│   │   │   └── tools.py
│   │   ├── services/          # 业务逻辑
│   │   │   ├── auth_service.py
│   │   │   ├── chat_service.py
│   │   │   ├── knowledge_service.py
│   │   │   ├── consultation_service.py
│   │   │   ├── document_service.py
│   │   │   ├── compliance_service.py
│   │   │   └── tools_service.py
│   │   ├── core/              # 核心配置
│   │   │   ├── config.py     # 配置文件
│   │   │   ├── database.py   # 数据库配置
│   │   │   ├── deps.py       # 依赖注入
│   │   │   ├── security.py   # 安全配置
│   │   │   └── vector_db.py  # 向量数据库
│   │   └── utils/            # 工具函数
│   ├── scripts/               # 脚本文件
│   │   ├── init_admin.py      # 初始化管理员
│   │   └── init_document_templates.py # 初始化文书模板
│   ├── tests/                 # 测试
│   ├── main.py               # 应用入口
│   └── requirements.txt      # Python依赖
├── frontend/                   # 前端项目
│   ├── src/
│   │   ├── api/              # API调用
│   │   │   ├── auth.js
│   │   │   ├── chat.js
│   │   │   ├── knowledge.js
│   │   │   ├── consultation.js
│   │   │   ├── document.js
│   │   │   ├── compliance.js
│   │   │   └── tools.js
│   │   ├── components/       # 公共组件
│   │   ├── views/            # 页面组件
│   │   │   ├── Home.vue      # 首页
│   │   │   ├── Login.vue     # 登录
│   │   │   ├── Register.vue  # 注册
│   │   │   ├── Profile.vue   # 个人中心
│   │   │   ├── Chat.vue      # AI对话
│   │   │   ├── Knowledge.vue # 法律知识
│   │   │   ├── Consultation.vue # 法律咨询
│   │   │   ├── ConsultationResult.vue # 咨询结果
│   │   │   ├── Document.vue  # 法律文书
│   │   │   ├── DocumentDetail.vue # 文书详情
│   │   │   ├── Compliance.vue # 合规审核
│   │   │   ├── ComplianceDetail.vue # 审核详情
│   │   │   └── Tools.vue     # 辅助工具
│   │   ├── store/            # Pinia状态管理
│   │   │   ├── user.js
│   │   │   └── auth.js
│   │   ├── router/           # Vue Router配置
│   │   │   └── index.js
│   │   └── utils/            # 工具函数
│   │       ├── request.js     # Axios封装
│   │       └── auth.js       # 认证工具
│   ├── public/               # 静态资源
│   ├── index.html
│   └── package.json
├── chroma_db/               # ChromaDB向量数据库
├── docs/                    # 文档
├── docker/                   # Docker配置
├── .env.example             # 环境变量示例
└── README.md
```

## 首页布局

### 功能入口
首页提供6个核心功能入口：
1. **AI对话** 💬 - 智能法律问答
2. **法律知识** 📚 - 法条查询和案例
3. **法律咨询** 💡 - 专业法律咨询
4. **法律文书** 📝 - 文书生成和优化
5. **合规审核** ✅ - 合同和制度审核
6. **辅助工具** 🔧 - 法律计算器和日历

### 功能亮点
- **智能问答**：24小时在线，秒级响应
- **文书生成**：专业模板，一键生成
- **合规检测**：智能识别，风险预警

### 热门场景
支持快速咨询的热门法律场景：
- 劳动纠纷 💼
- 婚姻家庭 💒
- 民间借贷 💰
- 交通事故 🚗
- 消费维权 🛒
- 知识产权 ©️

### 法律小贴士
展示实用的法律知识提示，帮助用户了解基础法律常识。

## 快速开始

### 环境要求
- Python 3.8+
- Node.js 16+
- SQLite 3（默认，无需额外安装）
- MySQL 8.0+（可选）
- Docker & Docker Compose（可选）

### 后端启动

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python run_server.py
```

后端服务将在 `http://localhost:8000` 启动

### 前端启动

```bash
cd frontend
npm install
npm run dev
```

前端服务将在 `http://localhost:5173` 启动

### 使用Docker启动

```bash
docker-compose up -d
```

## 默认管理员账号

系统启动后会自动创建默认管理员账号：

| 字段 | 值 |
|------|-----|
| 用户名 | `admin` |
| 密码 | `admin123` |
| 邮箱 | `admin@ailegalagent.com` |

**提示**: 首次登录后请及时修改密码！

## 数据库配置

### SQLite（默认）
系统默认使用SQLite数据库，数据库文件位于 `backend/ailegalagent.db`，无需额外配置。

### MySQL（可选）
如需使用MySQL，请按以下步骤配置：

1. 修改 `backend/app/core/config.py`：
```python
USE_SQLITE = False  # 改为 False
```

2. 确保项目根目录下有 `.env` 文件，配置MySQL连接信息：
```env
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=your_username
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=ailegalagent
```

3. 重启后端服务

## 向量数据库配置

系统使用ChromaDB作为向量数据库，用于法律知识检索。向量数据库默认存储在 `backend/chroma_db/` 目录。

首次运行时，系统会自动初始化向量数据库并导入法律数据。

## API文档

后端启动后，可以通过以下地址访问API文档：

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 开发规范

### 代码风格
- Python代码遵循PEP8规范
- JavaScript代码遵循ESLint规范
- 使用有意义的变量和函数命名

### 提交规范
- 提交前确保代码通过测试
- 运行lint检查
- 提交信息使用清晰的描述

### API规范
- 所有API必须有文档注释
- 使用Pydantic进行数据验证
- 统一的错误处理和响应格式

### 安全规范
- 敏感信息使用环境变量
- 密码使用bcrypt加密
- JWT Token有效期控制
- SQL注入防护

## 常见问题

### 1. 后端启动失败
- 检查Python版本是否为3.8+
- 确认依赖是否安装完整
- 检查端口8000是否被占用

### 2. 前端无法连接后端
- 确认后端服务已启动
- 检查API地址配置
- 查看浏览器控制台错误信息

### 3. 向量数据库初始化失败
- 确认ChromaDB依赖已安装
- 检查磁盘空间是否充足
- 查看后端日志错误信息

## 免责声明

本AI法律助手提供的所有法律信息、咨询建议和文书模板仅供参考，不构成正式法律意见。具体法律问题请咨询专业律师。对于使用本服务产生的任何后果，开发者不承担任何责任。

## 许可证

MIT License

## 联系方式

- 问题反馈：通过GitHub Issues提交

---

**注意**：本项目仅供学习和研究使用，不得用于任何商业用途。

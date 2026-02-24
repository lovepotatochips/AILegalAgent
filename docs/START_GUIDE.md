# AI法律助手 - 项目启动指南

## 环境要求

- Python 3.8+
- Node.js 16+
- MySQL 8.0+

## 快速启动

### 方式一：使用Docker（推荐）

```bash
docker-compose up -d
```

服务启动后访问：
- 前端：http://localhost:3000
- 后端API：http://localhost:8000
- API文档：http://localhost:8000/docs

### 方式二：手动启动

#### 1. 启动后端

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

#### 2. 启动前端

```bash
cd frontend
npm install
npm run dev
```

## 项目结构

```
AILegalAgent/
├── backend/          # FastAPI后端
│   ├── app/
│   │   ├── api/      # API路由
│   │   ├── models/   # 数据模型
│   │   ├── schemas/  # 数据验证
│   │   ├── services/ # 业务逻辑
│   │   └── core/     # 核心配置
├── frontend/         # Vue3前端
│   └── src/
│       ├── api/      # API调用
│       ├── views/    # 页面组件
│       ├── store/    # 状态管理
│       └── router/   # 路由配置
└── docker/          # Docker配置
```

## 核心功能

1. **AI智能对话** - 多轮对话、上下文记忆
2. **法律知识查询** - 法条、案例、常识
3. **智能法律咨询** - 各类法律问题解答
4. **法律文书服务** - 生成、优化、审核
5. **合规审核服务** - 合同、制度审核
6. **案件辅助工具** - 维权指引、证据收集
7. **辅助工具集合** - 计算器、日历、收藏

## API接口

- 认证：`/api/auth/*`
- 对话：`/api/chat/*`
- 法律知识：`/api/knowledge/*`
- 法律咨询：`/api/consultation/*`
- 法律文书：`/api/document/*`
- 合规审核：`/api/compliance/*`
- 案件辅助：`/api/case/*`
- 辅助工具：`/api/tools/*`

## 开发注意事项

1. 后端代码修改后，uvicorn会自动重载
2. 前端使用Vite，支持热更新
3. 数据库表结构请参考 `docker/mysql/init.sql`
4. 所有API返回JSON格式
5. 前端使用Vant移动端UI组件库

## 故障排查

### 后端启动失败
- 检查Python版本是否为3.8+
- 检查依赖是否安装成功
- 检查MySQL连接配置

### 前端启动失败
- 检查Node.js版本是否为16+
- 检查npm依赖是否安装
- 检查端口3000是否被占用

### 数据库连接失败
- 确认MySQL服务已启动
- 检查数据库配置（`.env`文件）
- 确认数据库用户权限

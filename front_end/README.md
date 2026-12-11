# 云笔记前端项目

基于 Vue 3 + Vite + Element Plus 的云笔记管理系统

## 技术栈

- Vue 3 - 渐进式 JavaScript 框架
- Vite - 下一代前端构建工具
- Element Plus - Vue 3 UI 组件库
- Axios - HTTP 请求库
- Vue Router - 路由管理
- Pinia - 状态管理

## 开发环境

- Node.js >= 16.0.0
- npm >= 8.0.0

## 安装依赖

```bash
npm install
```

## 启动开发服务器

```bash
npm run dev
```

## 构建生产版本

```bash
npm run build
```

## 发布和旧书签

Render Static Site 的 Root Directory 填 `front_end`，Build Command 填 `npm ci && npm run build`，Publish Directory 填 `dist`。该配置假设前端独占域名根路径。手工发布时，将本次构建的整个 `front_end/dist/` 作为同一版本通过 HTTP(S) 提供服务。毕业设计目录中的 `dist/` 是单独保存的交付快照。

新书签形如 `/#/ai-assistant`。构建还会生成 `ai-assistant/index.html` 等固定旧入口，静态服务器需启用目录首页。对于 `/notes/42` 和 `/notes/42/edit` 等含动态 ID 的旧书签，在 Render 的 Redirects/Rewrites 中设置 Source `/notes/*`、Destination `/index.html`、Action `Rewrite`。该规则让应用在原网址启动，再将路径、查询参数和锚点迁移到 hash。发布后可直接打开 `/ai-assistant`、`/ai-assistant/index.html` 和 `/notes/42/edit`，登录后应返回原页面，刷新后地址仍有效。

## 预览生产构建

```bash
npm run preview
```

## 项目结构

```
front_end/
├── public/          # 静态资源
├── src/             # 源代码
│   ├── api/        # API 接口
│   ├── assets/     # 资源文件
│   ├── components/ # 组件
│   ├── layout/     # 布局
│   ├── router/     # 路由
│   ├── store/      # 状态管理
│   ├── utils/      # 工具函数
│   ├── views/      # 页面
│   ├── App.vue     # 根组件
│   └── main.js     # 入口文件
├── .env.development    # 开发环境变量
├── .env.production     # 生产环境变量
├── index.html          # HTML 模板
├── package.json        # 项目配置
└── vite.config.js      # Vite 配置
```

## 后端接口

后端服务地址：http://localhost:8080/api

## 开发规范

- 使用 Vue 3 Composition API
- 组件使用 `<script setup>` 语法
- 遵循 ESLint 代码规范
- 使用 Git 进行版本控制

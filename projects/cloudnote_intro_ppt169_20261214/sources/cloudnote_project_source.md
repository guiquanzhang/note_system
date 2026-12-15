# CloudNote 云笔记管理系统：汇报素材整理

> 整理日期：2026-12-14  
> 依据：`D:\张桂泉\Desktop\manage_system` 当前工作区源码、`README.md`、`pom.xml`、`front_end/package.json`、数据库脚本及仓库 Git 历史中的项目说明。  
> 原则：功能与数据以当前源码可验证内容为准；仓库 README 或旧资料中与实现不一致的描述不作为已完成能力呈现。

## 1. 项目身份与定位

- 项目名称：CloudNote 云笔记管理系统。
- 项目类型：毕业设计项目、前后端分离 Web 应用。
- 作者信息：张桂泉，学号 23002953。
- 核心定位：面向个人学习与技术记录场景的轻量级云笔记工作台，形成“记录—整理—检索—回顾—AI 辅助”的闭环。
- 目标用户：需要沉淀课程笔记、技术文档和学习资料的个人用户。
- 典型场景：富文本记录课程或技术笔记；按分类和标签整理内容；搜索历史笔记；误删后从回收站恢复；通过统计回顾记录节奏；用 AI 学习助手辅助理解编程问题。

## 2. 功能版图（以当前源码为准）

### 2.1 用户与个人中心

- 注册、登录、退出登录。
- 密码使用 BCrypt 哈希存储与校验。
- 登录成功后签发 JWT；当前 `application.yml` 配置有效期为 7 天。
- 获取与修改个人资料、修改密码、上传头像。
- 前端路由守卫拦截未登录页面；Axios 自动注入 `Authorization: Bearer <token>`。

### 2.2 笔记工作台

- 新建、查看、编辑、软删除、恢复、永久删除、清空回收站。
- 笔记字段覆盖标题、富文本内容、分类、标签、创建时间、更新时间、删除状态与删除时间。
- Quill 富文本编辑器支持标题、加粗、斜体、下划线、删除线、列表、引用、代码块、链接、图片等常见排版能力。
- 笔记内图片可本地上传，后端生成 UUID 文件名；头像与笔记图片接口均限制为图片类型且单文件不超过 5 MB。
- 列表按更新时间倒序并分页。
- 搜索按标题或正文内容进行关键词匹配，前端提供独立搜索页。
- 以 `user_id` 隔离个人数据，服务层在读取、更新、删除时校验所有权。

### 2.3 分类与标签

- 分类支持创建、编辑、删除、列表查询，笔记可归入分类。
- 标签支持创建、删除、列表与使用次数统计；标签云按使用频率改变视觉权重。
- 保存笔记时自动解析标签字符串，查询或创建对应标签，并写入 `note_tag` 关联。
- 删除标签时同步清理关联关系；分类删除后笔记保留为未分类。

### 2.4 回收站

- 删除采用逻辑删除：`deleted=1` 并记录 `deleted_at`。
- 支持查看回收站、单条恢复、永久删除与清空回收站。
- 分析统计不计入回收站记录，避免已删除内容污染活跃数据。

### 2.5 笔记分析

- 统计口径为当前登录账户，不读取正文内容。
- 展示当前笔记数、回收站数量、近 7 日新增数。
- 展示近 7 日创建趋势。
- 按分类聚合活跃笔记数量并排序。
- 后端使用 `JdbcTemplate` 聚合查询，前端用原生 CSS 条形图呈现。

### 2.6 AI 学习助手

- 定位为编程与技术问题解答助手，内置系统提示词、快捷问题和 Markdown 回复渲染。
- 支持保留最近 6 条历史消息作为上下文。
- 配置页包含 5 家供应商入口：Groq、智谱 AI、硅基流动、Cohere、Hugging Face。
- 其中 Groq、智谱 AI、硅基流动通过后端 `/api/ai/chat` 统一代理，规避浏览器跨域；Cohere 与 Hugging Face 由前端直连。
- 各供应商的 API Key 与模型 ID 按供应商分别保存在浏览器 localStorage，不上传业务数据库。
- 设置页可拉取部分供应商的模型目录；无目录接口时引导用户查看官方模型列表并手动填写模型 ID。
- AI 助手是通用学习问答能力，不宣称自动生成笔记、自动总结或 RAG 知识库。

### 2.7 外观与可访问性

- 支持亮色、暗色、护眼蓝三种主题模式，包含跟随系统选项。
- 支持全局字体档位和编辑器字号调整。
- 主布局具有桌面侧栏与移动端抽屉导航的响应式适配。
- 提供毛玻璃与轻量动效样式；主要界面使用 Element Plus 组件体系。

## 3. 系统架构

### 3.1 总体形态

- 前后端分离：Vue 3 单页应用通过 REST API 调用 Spring Boot 后端。
- 前端层：Vue Router 管理页面路由与登录守卫；Pinia 管理用户、笔记、分类状态；Axios 统一请求与错误处理；Element Plus 提供交互组件；Quill 提供富文本编辑；Marked 渲染 AI Markdown。
- 后端层：Controller 接收入参与鉴权信息；Service 负责业务规则、事务与所有权校验；Mapper 通过 MyBatis-Plus 或注解 SQL 访问数据；统一 `Result<T>` 响应；`GlobalExceptionHandler` 统一异常；`JwtInterceptor` 验证令牌并把用户 ID 写入请求属性与 `UserContext`。
- 数据层：MySQL 8，核心关系为用户—笔记、用户—分类、用户—标签、笔记—标签多对多。
- 外部服务：AI 供应商 API，通过代理或前端直连访问；具体可用性、额度与模型以用户自己的供应商账户为准。

### 3.2 代码与技术栈

| 层级 | 主要技术 | 说明 |
| --- | --- | --- |
| 后端 | Spring Boot 2.7.18 | Web、Validation、事务、RestTemplate、JdbcTemplate |
| 数据访问 | MyBatis-Plus 3.5.3.1、MySQL 8 | 分页、逻辑删除、注解与 XML 查询 |
| 认证安全 | JJWT 0.11.5、Hutool BCrypt | 无状态令牌、密码哈希、用户数据隔离 |
| 前端 | Vue 3.4.21、Vite 5.2、Vue Router 4.6、Pinia 2.3 | 组件化、路由守卫、模块状态管理 |
| UI 与内容 | Element Plus 2.12、Vue Quill 1.2、Marked 18 | 管理台交互、富文本、AI Markdown |
| 部署 | Docker 多阶段构建、Maven 3.9、Temurin 17 | 后端容器暴露 10000 端口；前端为 Vite 静态构建 |

### 3.3 可验证工程规模

- 后端 Java 生产源码：45 个文件，约 1,928 行。
- 前端 Vue 单文件组件：18 个，约 3,928 行。
- 前端 `src` JavaScript 模块：21 个，约 1,454 行。
- 合计生产源码：84 个文件，约 7,310 行。
- 后端控制器：7 个，共 28 个 HTTP 接口映射。
- 后端测试：1 个控制器集成测试类，包含 10 个注册校验相关用例；前端：1 个 Node 测试文件，覆盖 AI 供应商配置与协议解析。

## 4. 数据设计

### 4.1 实际业务关系

- `user`：用户主表，用户名唯一。
- `category`：归属用户的一对多分类。
- `note`：归属用户；可关联一个分类；保留 `deleted` 与 `deleted_at` 支持回收站。
- `tag`：归属用户的标签，包含名称与颜色。
- `note_tag`：笔记与标签的多对多关联表。
- 核心隔离原则：所有业务查询都带当前用户 ID。

### 4.2 必须如实说明的现状

- `schema.sql` 只创建了 `user`、`category`、`note`、`note_comment` 四张表；运行时代码使用的 `tag`、`note_tag` 由实体与 Mapper 定义，但基础建库脚本未同步补齐，部署时需要额外补齐或更新迁移脚本。
- `note_comment` 实体、Mapper 和建表语句存在，但没有评论 Controller/Service 与前端页面，不作为已实现功能展示。
- `note` 表定义了标题与正文的 FULLTEXT 索引，但当前搜索服务实际使用 MyBatis-Plus 的 `LIKE` 匹配标题或正文，不能宣称已实现 MySQL 全文检索引擎。

## 5. 安全与工程设计

### 5.1 已落地措施

- BCrypt 密码哈希，不在登录响应中返回密码。
- JWT 拦截器保护除登录、注册、静态上传资源和错误路径之外的接口。
- 笔记、分类、标签的核心操作校验 `userId` 所有权。
- 使用参数化 Mapper/MyBatis-Plus 访问数据库，降低 SQL 注入风险。
- 统一响应结构与全局异常处理；DTO 使用 Bean Validation 做入参校验。
- 前端统一处理 401 并清理登录态。
- 后端 Dockerfile 采用构建与运行分离的多阶段镜像。

### 5.2 下一步加固方向

- 将 JWT 密钥、数据库密码等敏感配置迁出源码并轮换已有默认值。
- 收敛 CORS 允许来源；统一使用语义化 HTTP 状态码；补充限流与更细粒度校验。
- AI Key 目前由浏览器持有，后续可改为后端密钥托管、加密与额度治理。
- 上传文件从本地磁盘迁移到对象存储并增加持久化、病毒扫描和访问控制。
- 补齐 `schema.sql` 与运行时表结构的一致性，引入迁移工具。
- 扩大测试覆盖到笔记权限、回收站、标签事务、AI 代理与分析统计，并增加前端构建/AI 回归测试之外的业务测试。

## 6. 推荐汇报叙事（15 分钟）

1. 开场与项目定位（约 1 分钟）：CloudNote 是个人知识工作台，不只做笔记 CRUD。
2. 问题与用户旅程（约 1.5 分钟）：记录、整理、找回、回顾、学习辅助。
3. 全景功能地图（约 1.5 分钟）：围绕个人工作区展示功能闭环。
4. 技术架构（约 2 分钟）：从浏览器到 Vue、REST、Spring Boot、MySQL 与 AI 的完整链路。
5. 数据模型与隔离（约 1.5 分钟）：核心实体、软删除、多对多标签及边界。
6. 核心链路一：认证与数据隔离（约 1.5 分钟）。
7. 核心链路二：笔记保存、标签关联、回收站（约 1.5 分钟）。
8. 特色能力：笔记分析与多模型 AI 助手（约 1.5 分钟）。
9. 工程质量与真实边界（约 1.5 分钟）：已完成、待加固、路线图。
10. 总结与展望（约 0.5 分钟）。

## 7. 不能写入“已完成”的表述

- RBAC/多角色权限管理：当前为个人用户模型，没有角色与权限表。
- Swagger/Knife4j 在线文档：依赖在 `pom.xml` 中已注释，未启用。
- ECharts 可视化：依赖存在，但当前分析页使用原生 CSS 柱条，没有 ECharts 实例。
- Excel 导入导出：EasyExcel 依赖存在，但源码未发现实际功能入口。
- 评论、笔记分享、协同编辑、版本历史、Markdown 导出、RAG/向量检索、自动摘要。
- Redis 缓存、消息队列、微服务、高并发或性能压测结论。
- 全文检索引擎：当前是 `LIKE` 关键词搜索。
- “AI 已接入所有供应商后端”：只有 Groq、智谱、硅基流动走代理，Cohere 与 Hugging Face 为浏览器直连。

## 8. 事实来源索引

- `README.md`、`pom.xml`、`Dockerfile`、`front_end/package.json`
- `src/main/resources/application.yml`、`src/main/resources/db/schema.sql`
- `src/main/java/com/cloudnote/controller/*`
- `src/main/java/com/cloudnote/service/impl/*`
- `src/main/java/com/cloudnote/interceptor/JwtInterceptor.java`
- `src/main/java/com/cloudnote/util/JwtUtil.java`
- `src/main/java/com/cloudnote/config/WebConfig.java`
- `src/main/java/com/cloudnote/config/CorsConfig.java`
- `src/main/java/com/cloudnote/exception/GlobalExceptionHandler.java`
- `front_end/src/router/index.js`、`front_end/src/layout/MainLayout.vue`
- `front_end/src/utils/aiProviders.js`、`front_end/src/views/ai/Assistant.vue`
- `front_end/src/views/analytics/Index.vue`、`front_end/src/views/note/Edit.vue`
- `src/test/java/com/cloudnote/controller/UserControllerTest.java`
- `front_end/tests/aiProviders.test.js`
- Git 历史中的 `docs/ppt-materials/00-项目资料总览.md`、`01-项目背景与需求分析.md`、`02-系统架构设计.md`、`09-PPT内容策划简报.md`

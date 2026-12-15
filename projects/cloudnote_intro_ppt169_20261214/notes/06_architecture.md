[过渡] 下面进入技术架构。CloudNote 采用前后端分离架构，主链路可以沿着浏览器、Vue 应用、REST 接口、Spring Boot 分层和 MySQL 这条路径理解。

用户浏览器访问 Vue 3 单页应用。前端使用 Vite 构建，Vue Router 负责路由与登录守卫，Pinia 管理用户、笔记和分类状态。页面层使用 Element Plus 提供交互组件，Quill 负责富文本编辑，Marked 负责渲染 AI 返回的 Markdown。所有业务请求通过 Axios 统一发出，自动附带 Bearer Token，并按照后端统一的 `Result<T>` 结构解包。

[停顿] 请求进入后端后，先经过 JWT 拦截器，再由 Controller 接收参数，Service 执行业务和所有权校验，Mapper 访问数据库。后端共有 7 个控制器，并统一处理参数校验和异常。

右侧是 AI 接入的两条路径。Groq、智谱 AI 和硅基流动通过 `/api/ai/chat` 由后端代理转发，解决浏览器跨域问题。Cohere 和 Hugging Face 由浏览器直接请求，供应商配置和 API Key 按供应商分别保存在本地。后端的交付形态使用 Docker 多阶段构建镜像。

要点：五层主链路；前端模块和后端分层；两种 AI 访问路径；Docker 多阶段构建。

时长：1 分 40 秒

弹性：如果前面的项目背景耗时偏长，本页可以省略 Element Plus、Quill、Marked 的逐个点名，只强调 Vue、REST、Spring Boot 和 MySQL 主路径。

资料依据：`sources/cloudnote_project_source.md` 第 3 节；`AIController.java`；`front_end/src/utils/aiProviders.js`；`Dockerfile`。
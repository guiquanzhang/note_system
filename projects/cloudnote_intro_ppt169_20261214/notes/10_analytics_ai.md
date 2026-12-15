[过渡] 完成记录、整理和找回之后，CloudNote 又补上了回顾和答疑两个能力。

左栏是笔记分析。它的统计范围严格限定在当前登录账户，不读取正文内容。页面展示当前活跃笔记数、回收站数量和近 7 日新增数，并按创建日期统计近 7 日趋势，没有记录的日期补零。分类维度则聚合活跃笔记并排序。后端使用 `JdbcTemplate` 执行只读聚合查询，前端用原生 CSS 条形图呈现，没有使用 ECharts 实例。

右栏是 AI 学习助手。它定位为编程和技术问题助手，调用模型时保留最近 6 条历史消息，回复使用 Markdown 渲染。供应商分为两种模式：Groq、智谱 AI 和硅基流动走统一后端代理，Cohere 与 Hugging Face 由浏览器直连。API Key 和模型 ID 按供应商分别保存在浏览器 `localStorage` 中。

[停顿] 同时要明确能力边界：当前没有自动总结、RAG 检索或自动生成笔记。它提供的是通用学习问答，而不是接入个人知识库的智能体。

要点：账户级统计、近 7 日趋势与分类聚合；JdbcTemplate 与 CSS 条形图；5 家 AI 供应商与两种路径；6 条上下文；能力边界。

时长：1 分 25 秒

资料依据：`sources/cloudnote_project_source.md` 第 2.5、2.6 节；`NoteAnalyticsController.java`；`front_end/src/views/analytics/Index.vue`；`AIController.java`；`front_end/src/utils/aiProviders.js`。
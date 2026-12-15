[过渡] 架构解决了职责分工，数据模型决定业务边界。CloudNote 的核心原则是：用户 ID 是所有业务数据的隔离边界。

左侧 `user` 是身份主体。一个用户可以拥有多篇 `note`、多个 `category` 和多个 `tag`。笔记可以属于一个分类，也可以通过 `note_tag` 关联多个标签。因此，笔记与标签是多对多关系，分类与笔记是一对多关系。

`note` 表里有两个关键字段：`deleted` 和 `deleted_at`。删除笔记时，系统把 `deleted` 置为 1，并记录删除时间，而不是立刻移除记录。这就是回收站能够恢复的数据基础。所有读取、更新和删除操作，都在 Service 层校验当前 `userId` 是否拥有目标数据。

[停顿] 这里也需要如实说明一个边界：`note_comment` 的表、实体和 Mapper 已经存在，但目前没有对应的 Controller 和 Service，所以我没有把评论功能算作已完成能力。另一个需要改进的点是基础建库脚本与运行时表结构的一致性，这一点会在第 11 页展开。

要点：user 中心；category 一对多；note 与 tag 多对多；软删除字段；所有权校验；评论结构不计入已完成功能。

时长：1 分 25 秒

弹性：时间紧张时，可只讲 user、note、note_tag 和软删除字段，把预留结构留到工程边界页说明。

资料依据：`sources/cloudnote_project_source.md` 第 4、5 节；`NoteServiceImpl.java`；`TagMapper.java`；`NoteTagMapper.java`；`schema.sql`。
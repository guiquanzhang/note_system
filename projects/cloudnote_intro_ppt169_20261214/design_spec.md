# CloudNote 项目介绍 - Design Spec

## I. Project Information

| Item | Value |
| ---- | ----- |
| **Project Name** | CloudNote 云笔记管理系统 |
| **Canvas Format** | PPT 16:9 (1280x720) |
| **Page Count** | 12 pages |
| **Design Style** | Tech-forward, conclusion-first, editorial business |
| **Template Basis** | `anthropic` template, localized and adapted for CloudNote |
| **Target Audience** | Software engineering teachers, thesis reviewers, and classmates with foundational Web development knowledge |
| **Use Case** | 15-minute graduation project / course project presentation |
| **Core Message** | CloudNote connects note capture, organization, retrieval, recovery, reflection, and AI-assisted learning in one personal workspace, with an honest account of its architecture, engineering boundaries, and next steps |
| **Presenter** | 张桂泉（学号 23002953） |
| **Created Date** | 2026-12-14 |

### Timing Goal

- Planned speaking time: **14:10**
- Reserved buffer: **0:50**
- Hard target: finish within **15:00**

---

## II. Canvas Specification

| Property | Value |
| -------- | ----- |
| **Format** | PPT 16:9 |
| **Dimensions** | 1280 × 720 px |
| **viewBox** | `0 0 1280 720` |
| **Margins** | Left/right 60px, top 36px, bottom 40px |
| **Header Area** | y = 36–136px, kicker plus one-line action title |
| **Content Area** | x = 60–1220px, y = 158–642px |
| **Footer Area** | y = 670–704px, page number and short source/context line |

---

## III. Visual Theme

### Theme Style

- **Style**: Tech-forward editorial presentation derived from the confirmed `anthropic` template
- **Theme**: Hybrid; dark cover and closing pages, light content pages
- **Tone**: Clear, credible, structured, modern, restrained
- **Visual idea**: Treat the note lifecycle like a connected knowledge system. Use a dark “knowledge network” cover and closing, then bright white evidence pages with orange emphasis, blue process paths, and green implemented capabilities.
- **Composition rule**: Flat SVG shapes with purposeful grouping. Avoid decorative emoji, excess pills, dense paragraphs, and pseudo-dashboard clutter.

### Color Scheme

| Role | HEX | Purpose |
| ---- | --- | ------- |
| **Dark Background** | `#1A1A2E` | Cover and closing base |
| **Dark Background Alt** | `#16213E` | Dark gradient midpoint and deep panels |
| **Page Background** | `#FFFFFF` | Content page base |
| **Secondary Background** | `#F8FAFC` | Cards, light panels, diagram backgrounds |
| **Primary Accent** | `#D97757` | Key data, action titles, emphasis, active path |
| **Tech Blue** | `#4A90D9` | Architecture paths, process steps, links |
| **Success Green** | `#10B981` | Implemented capabilities and positive indicators |
| **Warning Coral** | `#EF4444` | Honest gap markers and cautions |
| **Body Text** | `#1A1A2E` | Primary content on light pages |
| **Secondary Text** | `#64748B` | Supporting descriptions and captions |
| **Border / Divider** | `#E2E8F0` | Card outlines and separators |
| **Muted Light Text** | `#CBD5E1` | Decorative labels on dark backgrounds |

### Gradient Scheme

```xml
<linearGradient id="darkBg" x1="0%" y1="0%" x2="100%" y2="100%">
  <stop offset="0%" stop-color="#1A1A2E"/>
  <stop offset="50%" stop-color="#16213E"/>
  <stop offset="100%" stop-color="#0F0F1A"/>
</linearGradient>

<linearGradient id="orangeAccent" x1="0%" y1="0%" x2="100%" y2="0%">
  <stop offset="0%" stop-color="#D97757"/>
  <stop offset="100%" stop-color="#E8956F"/>
</linearGradient>

<linearGradient id="blueAccent" x1="0%" y1="0%" x2="100%" y2="0%">
  <stop offset="0%" stop-color="#4A90D9"/>
  <stop offset="100%" stop-color="#65B4E8"/>
</linearGradient>
```

---

## IV. Typography System

### Font Plan

**Recommended preset**: P1 — modern business / technology

| Role | Chinese | English / Numerals | Fallback |
| ---- | ------- | ------------------ | -------- |
| **Title** | Microsoft YaHei | Microsoft YaHei | Arial |
| **Body** | Microsoft YaHei | Microsoft YaHei | Arial |
| **Code** | Microsoft YaHei | Consolas | Monaco |
| **Emphasis** | Microsoft YaHei Bold | Microsoft YaHei Bold | Arial Bold |

**Primary font stack**: `"Microsoft YaHei", Arial, sans-serif`  
**Code font stack**: `Consolas, "Microsoft YaHei", monospace`

### Font Size Hierarchy

**Baseline**: body = 20px for light content pages; dense evidence blocks may use 18px.

| Purpose | Size | Weight | Usage |
| ------- | ---- | ------ | ----- |
| Cover title | 56px | Bold | Slide 01 |
| Closing title | 50px | Bold | Slide 12 |
| Content title | 34px | Bold | Slides 02–11, single line |
| Section / card title | 22–24px | Bold | Card and panel headings |
| Subtitle | 20–22px | Semibold | Page context and lead statements |
| **Body content** | **18–20px** | Regular | Descriptions, bullets, annotations |
| Label / data caption | 14–16px | Medium | Axis labels, captions, tags |
| Footer / page number | 12–14px | Regular | Page navigation and source note |
| Large metric | 42–52px | Bold | KPI values |

### Copy Rules

- Slide titles state a conclusion or clear subject and omit terminal periods.
- Keep each content title on one line.
- Prefer concrete verbs and nouns. Avoid inflated phrases, em dashes, slogan trios, and decorative middle dots.
- All visible claims must be verifiable from `sources/cloudnote_project_source.md`.

---

## V. Layout Principles

### Page Structure

- **Header**: 6px orange top rule on light pages; kicker at y=50; 34px title baseline near y=105.
- **Content**: y=158–642px with consistent 20–24px gutters.
- **Footer**: thin top divider at y=672; page number at x=640 or right-aligned; concise context label at left.

### Common Layout Modes

| Mode | Applied Slides | Purpose |
| ---- | -------------- | ------- |
| Single-column dark hero | 01, 12 | Opening and closing with core message |
| KPI card grid | 02 | Quantified project overview |
| Left-right evidence split | 03, 10, 11 | Problem/response, analytics/AI, strengths/gaps/roadmap |
| Horizontal process flow | 04, 08, 09 | Lifecycle and security sequences |
| Two-image gallery plus takeaways | 05 | Existing UI captures at original 16:9 ratio |
| Layered architecture diagram | 06 | Frontend, API, backend, data and AI connections |
| Entity relationship diagram | 07 | Core data objects and ownership boundary |

### Spacing Specification

| Element | Current Project |
| ------- | --------------- |
| Card gap | 24px |
| Content block gap | 28–36px |
| Card padding | 24–28px |
| Card border radius | 12px in light pages |
| Icon-text gap | 10–12px |
| Top-bottom image group height | 320px |
| Three-column card width | 360–372px |

### Visual Hierarchy Rules

- Use orange for the main point and key number, blue for system flow, green for implemented capability, coral only for verified gaps.
- Keep no more than four semantic colors on a single content page.
- Group every card, process step, icon-label pair, header, and footer in a `<g>` with a descriptive `id`.
- Use `filter` only for subtle card shadows on light pages; otherwise rely on borders and whitespace.

---

## VI. Icon Usage Specification

### Source

- **Built-in icon library**: `templates/icons/` (640 solid icons)
- **SVG usage**: `<use data-icon="icon-name" x="" y="" width="" height="" fill="#HEX"/>`
- The executor may only use icon names from the verified inventory below.

### Verified Icon Inventory

| Purpose | Icon Name | Page |
| ------- | --------- | ---- |
| Project overview / records | `file` | 02, 04 |
| Fast capture | `file-plus` | 04, 09 |
| Category organization | `folder` | 03, 04, 07 |
| Tag organization | `tag` | 03, 04, 07, 09 |
| Search | `magnifying-glass` | 04 |
| Recycle and recovery | `recycle` | 03, 04, 09 |
| Notes analytics | `chart-bar` | 04, 10 |
| AI assistant | `robot` | 03, 04, 10 |
| User identity | `user` | 07, 08 |
| Password security | `lock-closed` | 08 |
| Token and key | `key` | 08 |
| Authentication shield | `shield-check` | 08, 11 |
| Database | `database` | 06, 07 |
| Backend server | `server` | 06 |
| Frontend layers | `layers` | 06 |
| Code modules | `code` | 02, 06 |
| Cloud deployment | `cloud` | 06, 11 |
| Insight / reflection | `lightbulb` | 03, 10 |
| Next steps | `rocket` | 11 |
| Capability check | `circle-checkmark` | 02, 05, 11 |
| Confirmed gap | `triangle-exclamation` | 11 |
| Editing | `pencil` | 04, 09 |
| Uploaded images | `image` | 04, 06 |
| Configuration | `sliders` | 10 |
| Timeline | `clock` | 04, 10 |
| Branch / version workflow | `git-branch` | 11 |

---

## VII. Chart Reference List

| Chart Type | Reference Template | Used In | Purpose |
| ---------- | ------------------ | ------- | ------- |
| `kpi_cards` | `templates/charts/kpi_cards.svg` | Slide 02 | Present four verified project scale indicators |
| `process_flow` | `templates/charts/process_flow.svg` | Slides 04, 08, 09 | Show the user journey, authentication chain, and note persistence chain |
| `org_chart` | `templates/charts/org_chart.svg` | Slide 06 | Guide the layered architecture hierarchy, rendered as a custom technical stack |

> No synthetic analytics values are shown. Slide 10 describes the analytics capability and calculation scope without inventing usage metrics.

---

## VIII. Image Resource List

Auto-scan source: `images/`; both images are existing repository assets and remain unmodified.

| Filename | Dimensions | Ratio | Page | Purpose | Type | Status | Layout Plan | Image Area | Text Area |
| -------- | ---------- | ----- | ---- | ------- | ---- | ------ | ----------- | ---------- | --------- |
| `login-offline-demo.png` | 1600×900 | 1.78 | 05 | Repository login interface capture | Existing UI capture | Existing | Wide gallery, no crop, `meet` fit | x=60, y=190, w=560, h=315 | Shared bottom takeaway band 1160×120 below |
| `notes-offline-demo.png` | 1600×900 | 1.78 | 05 | Repository notes workspace capture | Existing UI capture | Existing | Wide gallery, no crop, `meet` fit | x=660, y=190, w=560, h=315 | Shared bottom takeaway band 1160×120 below |

### Image Rules

- Use `preserveAspectRatio="xMidYMid meet"` and do not crop interface content.
- Wrap each screenshot in a thin neutral border with a caption above or below.
- Treat these as repository offline-demo captures, not as live cloud screenshots or newly generated artwork.
- No AI image generation is required; the Image_Generator phase is skipped.

---

## IX. Content Outline

### Part 1: Opening and Context (Slides 01–05)

#### Slide 01 — Cover

- **Layout**: Dark hero; knowledge-network motif; left-aligned title block or centered minimal composition; orange accent line; bottom author/date rail.
- **Title**: CloudNote 云笔记管理系统
- **Subtitle**: 基于 Spring Boot + Vue 3 的个人知识工作台
- **Info**: 张桂泉 · 学号 23002953｜毕业设计项目｜2026.12
- **Core line**: 记录、整理、找回、回顾与 AI 学习辅助
- **Timing**: 0:20
- **Notes focus**: Self-introduction and one-sentence positioning.

#### Slide 02 — Project Overview

- **Layout**: KPI cards plus one concise evidence strip.
- **Title**: CloudNote 已形成个人知识管理的完整闭环
- **Chart**: `kpi_cards`
- **Content**:
  - **28** 个 HTTP 接口，分布在 **7** 个控制器
  - **5** 家 AI 供应商入口，其中 **3** 家通过后端代理
  - **3** 种界面主题：亮色、暗色、护眼蓝
  - **84** 个生产源码文件，约 **7,310** 行前后端代码
  - Bottom line: 核心链路覆盖注册登录、富文本记录、分类标签、回收站、笔记分析与 AI 学习问答
- **Timing**: 1:00
- **Notes focus**: Lead with project scale, explain “complete loop”, avoid claiming production traffic.

#### Slide 03 — Problem and Positioning

- **Layout**: Left-right 5:5 split; left problem stack, right CloudNote response stack; orange connector arrow between.
- **Title**: 从碎片记录走向可检索、可恢复的个人知识库
- **Content**:
  - Left: 学习资料分散；分类与检索成本高；误删缺少回退；技术疑问缺少即时辅助
  - Right: 富文本笔记；分类与标签双维度；软删除回收站；多供应商 AI 学习助手
  - Positioning note: 面向个人学习与技术记录场景，保持轻量、清晰、可自主管理
- **Timing**: 1:10
- **Notes focus**: Connect real student/developer scenarios to implemented responses without citing unverified market data.

#### Slide 04 — User Journey and Feature Loop

- **Layout**: Horizontal six-step process flow; foundational strip below for account/security and data isolation.
- **Title**: 一条内容生命线贯穿六个使用环节
- **Chart**: `process_flow`
- **Content**:
  - 记录：Quill 富文本与本地图片上传
  - 整理：分类归档、标签自动创建与关联
  - 检索：标题/正文关键词匹配与分页
  - 恢复：软删除、单条恢复、永久删除
  - 回顾：近 7 日新增、分类分布分析
  - 学习：AI 对话、多供应商模型配置
  - Foundation: JWT 登录态、按用户隔离业务数据
- **Timing**: 1:20
- **Notes focus**: Walk the audience through one note’s lifecycle; emphasize the workflow unifies six modules.

#### Slide 05 — Interface Snapshot

- **Layout**: Two 16:9 image cards side by side, equal 560×315 display area, captions under each; bottom insight band.
- **Title**: 界面保持轻量，核心操作集中在笔记工作台
- **Images**: `login-offline-demo.png`, `notes-offline-demo.png`
- **Content**:
  - Caption 1: 登录入口｜账号认证与路由守卫
  - Caption 2: 笔记工作区｜内容组织与日常操作入口
  - Bottom: 侧栏按“工作区 / 资料整理”分组；支持亮色、暗色与护眼蓝主题；桌面与移动端采用响应式布局
- **Timing**: 1:00
- **Notes focus**: Use the two repository offline-demo captures only as interface evidence; do not claim a live network response.

### Part 2: Architecture and Implementation (Slides 06–10)

#### Slide 06 — System Architecture

- **Layout**: Four-layer horizontal stack: Client → Vue SPA → REST/JWT boundary → Spring Boot layers → MySQL; AI connection rail on the right.
- **Title**: 前后端分离架构把页面、业务与数据职责分开
- **Chart**: `org_chart` (adapted technical stack)
- **Content**:
  - Frontend: Vue 3 + Vite；Router 路由守卫；Pinia 状态；Element Plus；Quill 富文本；Marked
  - Boundary: Axios 统一请求；Bearer Token；统一 `Result<T>` 响应
  - Backend: Interceptor → Controller → Service → Mapper；全局异常；DTO 校验
  - Data: MySQL 8；MyBatis-Plus；核心业务按 `user_id` 隔离
  - External AI: Groq / 智谱 / 硅基流动经后端代理；Cohere / Hugging Face 浏览器直连
  - Deployment: Vite 静态构建；Docker 多阶段构建后端镜像
- **Timing**: 1:40
- **Notes focus**: Trace one request from browser to database; clarify the two AI access modes.

#### Slide 07 — Data Model and Isolation

- **Layout**: ER-style diagram centered on `user`; note hub in the middle; tag relation on right; implementation note rail below.
- **Title**: 用户 ID 是所有业务数据的隔离边界
- **Content**:
  - Core entities: `user`, `note`, `category`, `tag`, `note_tag`
  - Relationships: user 1:N note/category/tag；category 1:N note；note N:M tag via `note_tag`
  - Note state fields: `deleted`, `deleted_at` support recycle bin
  - Reserved: `note_comment` table/entity/mapper exists without Controller or Service; not presented as a completed feature
  - Security principle: reads, updates, deletes verify current `userId`
- **Timing**: 1:25
- **Notes focus**: Explain ownership checks and soft-delete fields; mention base schema drift in Slide 11.

#### Slide 08 — Authentication and Security Chain

- **Layout**: Horizontal process flow for login and request authorization; lower row of four security evidence cards with icons.
- **Title**: JWT 拦截器在业务入口前完成身份校验
- **Chart**: `process_flow`
- **Content**:
  - Flow: 注册/登录 → BCrypt 哈希校验 → 签发 JWT（当前配置 7 天）→ Axios 添加 Bearer Token → JwtInterceptor 验证 → 写入 request attribute / UserContext → Service 校验 `userId`
  - Evidence cards: BCrypt 密码存储；JWT 无状态认证；用户数据隔离；DTO 参数校验与统一异常
- **Timing**: 1:20
- **Notes focus**: Describe the login and subsequent request path clearly; avoid claiming RBAC or rate limiting.

#### Slide 09 — Core Note Persistence Chain

- **Layout**: Top horizontal 5-step process; bottom left active/trash state visual; bottom right concise transaction boundary card.
- **Title**: 保存一篇笔记时，系统同时维护标签关系与回收状态
- **Chart**: `process_flow`
- **Content**:
  - Flow: 编辑标题/正文/分类/标签 → 解析并去重标签 → 写入 `note` → 查询或创建 `tag` → 写入 `note_tag`
  - State change: 活跃笔记 `deleted=0`；软删除写入 `deleted=1` 与 `deleted_at`；支持恢复、永久删除、清空回收站
  - Transaction: 创建/更新笔记与标签关联处于 `@Transactional`；删除标签同步清理关联
- **Timing**: 1:35
- **Notes focus**: This is the main technical deep-dive; explain how one save operation coordinates multiple tables.

#### Slide 10 — Analytics and AI Assistant

- **Layout**: Two equal peer columns; left analytics capability panel, right AI architecture panel; no fabricated data values.
- **Title**: 分析与 AI 分别补齐回顾与答疑能力
- **Content**:
  - Analytics:
    - 统计范围仅为当前账户
    - 当前笔记数、回收站数、近 7 日新增
    - 按创建日期观察记录节奏
    - 按分类聚合活跃笔记
    - JdbcTemplate 聚合查询，前端用原生 CSS 条形图呈现
  - AI Assistant:
    - 编程与技术问答，保留最近 6 条历史消息
    - 5 家供应商入口；3 家后端代理，2 家前端直连
    - Markdown 回复渲染
    - API Key 按供应商保存在浏览器 localStorage
    - 不宣称自动总结、RAG 或笔记生成
- **Timing**: 1:25
- **Notes focus**: Clarify the analytics data boundary and how AI provider requests travel.

### Part 3: Engineering Reflection and Close (Slides 11–12)

#### Slide 11 — Engineering Status, Boundaries, and Roadmap

- **Layout**: Three columns: green “已落地” / coral “真实缺口” / blue “下一步”; footer note: assessment based on current source code.
- **Title**: 工程底盘已成形，下一步重点补齐一致性与测试
- **Content**:
  - 已落地:
    - Docker 多阶段构建
    - 统一 `Result<T>` 与全局异常
    - 响应式主布局与三种主题
    - 10 个后端注册校验用例、4 组前端 AI 协议用例
  - 真实缺口:
    - `schema.sql` 未包含运行时使用的 `tag`、`note_tag` 表
    - AI Key 由浏览器持有，CORS 当前允许任意来源
    - JWT/数据库默认敏感配置需要迁出并轮换
    - 自动化测试尚未覆盖笔记权限、回收站与标签事务
  - 下一步:
    - 先统一迁移脚本、密钥与 CORS 策略
    - 再补核心业务测试、对象存储与上传访问控制
    - 后续推进 AI 密钥托管、审计与运行监控
- **Timing**: 1:20
- **Notes focus**: This slide builds credibility. State the gaps directly and pair each with a concrete next step.

#### Slide 12 — Closing

- **Layout**: Dark closing page matching the cover; understated network motif; centered title and short line; author information.
- **Title**: 谢谢聆听，欢迎批评指正
- **Subtitle**: CloudNote｜面向个人学习与技术记录的知识工作台
- **Info**: 张桂泉 · 学号 23002953｜2026.12.14
- **Timing**: 0:35
- **Notes focus**: Brief summary sentence and handoff to Q&A.

### Timing Summary

| Slide | Time | Cumulative |
| ----- | ---- | ---------- |
| 01 | 0:20 | 0:20 |
| 02 | 1:00 | 1:20 |
| 03 | 1:10 | 2:30 |
| 04 | 1:20 | 3:50 |
| 05 | 1:00 | 4:50 |
| 06 | 1:40 | 6:30 |
| 07 | 1:25 | 7:55 |
| 08 | 1:20 | 9:15 |
| 09 | 1:35 | 10:50 |
| 10 | 1:25 | 12:15 |
| 11 | 1:20 | 13:35 |
| 12 | 0:35 | 14:10 |

---

## X. Speaker Notes Requirements

- Master file: `notes/total.md`
- Split files: `notes/01_cover.md` through `notes/12_closing.md`
- Each slide uses a level-1 heading matching its SVG filename stem, separated by `---`.
- Content style: formal, conversational, presentable Chinese with concrete explanation.
- Each note includes:
  - planned duration
  - opening hook or key message
  - 2–5 speaking cues with exact facts
  - transition sentence to the next slide
  - source locator for verification
- Notes must not introduce unsupported metrics, customer claims, or unimplemented capabilities.

---

## XI. Technical Constraints Reminder

1. Every SVG uses `viewBox="0 0 1280 720"` and matches width/height.
2. Use `<tspan>` for multi-line text; never use `<foreignObject>`.
3. Use HEX plus `fill-opacity` / `stroke-opacity`; never use `rgba()`.
4. Do not use `<style>`, `class`, `clipPath`, `mask`, `textPath`, `marker`, animations, scripts, or external CSS.
5. Do not use group opacity on `<g>`; apply opacity to each child.
6. Arrowheads use `<polygon>` triangles, not markers.
7. Group related elements in plain `<g>` blocks with descriptive `id` values.
8. Use built-in icon syntax `<use data-icon="verified-name" .../>` only.
9. Images use relative href `../images/<filename>` with `preserveAspectRatio="xMidYMid meet"`.
10. Run `svg_quality_checker.py` before post-processing and fix all errors.

---

## XII. Design Checklist

### Pre-generation

- [x] Confirmed template and eight decisions
- [x] Source claims mapped to evidence
- [x] Images analyzed by script
- [x] Each slide has one clear purpose and timing
- [x] 15-minute limit fits 14:10 plan plus buffer
- [x] Chart and icon references selected from verified indexes

### Post-generation

- [ ] All 12 SVGs exist and match viewBox
- [ ] No banned SVG features
- [ ] All titles fit on one line
- [ ] No text overlaps or clips at 1280×720
- [ ] Images preserve original 16:9 aspect ratio
- [ ] Every icon name exists in `icons_index.json`
- [ ] Claims match `sources/cloudnote_project_source.md`
- [ ] Speaker notes match 12 SVG filenames and timings
- [ ] `total_md_split.py`, `finalize_svg.py`, and `svg_to_pptx.py` run individually in order
- [ ] Exported PPTX opens and contains 12 slides with speaker notes

---

## XIII. Next Steps

1. Design Specification complete
2. Image approach uses existing repository images only; skip AI image generation
3. Enter Executor phase
4. Generate `svg_output/01_cover.svg` through `svg_output/12_closing.svg` sequentially
5. Write `notes/total.md`
6. Run post-processing and export
7. Render review images and inspect every slide


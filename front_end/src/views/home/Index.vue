<template>
  <div class="edition" lang="zh-CN">
    <div class="sheet">
      <header class="masthead">
        <span class="brand"><span class="mark" aria-hidden="true">记</span>云笔记</span>
        <nav aria-label="账户导航">
          <RouterLink to="/login">登录</RouterLink>
          <RouterLink class="outlined" to="/register">注册</RouterLink>
        </nav>
      </header>

      <main class="spread">
        <div class="intro">
          <p class="label">个人笔记本</p>
          <h1>随手记下，<br>回头再读。</h1>
          <p class="summary">把课堂要点、读书摘记和临时想法写在一起。用分类和标签整理，下次按关键词找回。</p>
          <RouterLink class="primary" to="/register">注册云笔记 <span aria-hidden="true">↗</span></RouterLink>
        </div>

        <article class="note" aria-labelledby="sample-title">
          <div class="note-head"><strong>笔记样例</strong><span>手记 / 01</span></div>
          <p class="label">分类 · 阅读</p>
          <h2 id="sample-title">重读时，给页边留个问题</h2>
          <p>上次读书只划了线。这次翻回来，已经想不起那句话为什么值得留下。</p>
          <p class="excerpt">下次摘一句话，也记一句：它让我想起了什么？</p>
          <footer class="tags">标签：读书方法、摘记</footer>
        </article>
      </main>
      <footer class="colophon">云笔记<span aria-hidden="true"> / </span>个人记录与整理</footer>
    </div>
  </div>
</template>

<style scoped>
.edition {
  --ink: #19334a;
  --muted: #475b64;
  --rule: #aab1ab;
  --serif: 'Noto Serif SC', 'Songti SC', SimSun, serif;
  min-height: 100vh;
  color: var(--ink);
  background: #f6f4ed;
  font-family: 'PingFang SC', 'Microsoft YaHei', sans-serif;
  line-height: 1.65;
}
.sheet { max-width: 70rem; margin: auto; padding: 0 clamp(1rem, 5vw, 4rem); }
.masthead, .brand, nav, .note-head { display: flex; align-items: center; }
.masthead, .note-head { justify-content: space-between; gap: 1rem; flex-wrap: wrap; }
.masthead { padding: 1.25rem 0; border-bottom: 2px solid var(--ink); }
.brand { gap: .65rem; font: bold 1.5rem var(--serif); }
.mark { padding: .25em; background: var(--ink); color: #fffdf6; font-size: 1.1rem; }
nav { gap: .5rem; }
a { display: inline-flex; align-items: center; justify-content: center; min-height: 44px; padding: 0 .9rem; color: var(--ink); text-decoration: none; }
a:hover { text-decoration: underline; text-underline-offset: .25em; }
a:focus-visible { outline: 3px solid #165788; outline-offset: 4px; }
.outlined { border: 1px solid var(--ink); }
.spread { display: grid; grid-template-columns: 1fr 1fr; align-items: center; gap: clamp(2rem, 7vw, 6rem); padding: clamp(3rem, 9vw, 8rem) 0; }
.label, .note-head, .tags, .colophon { color: var(--muted); font-size: .875rem; }
.label { margin: 0 0 1rem; letter-spacing: .12em; }
h1, h2, .excerpt { font-family: var(--serif); color: var(--ink); }
h1 { margin: 0; font-size: clamp(2.8rem, 5.6vw, 5rem); line-height: 1.18; }
.summary { max-width: 25em; margin: 1.5rem 0 2rem; color: var(--muted); line-height: 1.9; }
.primary { gap: 1.25rem; padding: .25rem 1.2rem; background: var(--ink); color: white; }
.note { min-width: 0; padding: clamp(1.25rem, 3vw, 2.5rem); border: 1px solid var(--rule); border-top: 3px solid var(--ink); background: #fffdf7; }
.note-head { padding-bottom: .8rem; margin-bottom: 2rem; border-bottom: 1px solid var(--rule); }
h2 { margin: 0 0 1rem; font-size: clamp(1.5rem, 2.6vw, 2rem); line-height: 1.45; }
.note p:not(.label) { line-height: 1.9; }
.excerpt { margin: 1.5rem 0; padding-left: 1rem; border-left: 2px solid var(--ink); }
.tags, .colophon { border-top: 1px solid var(--rule); padding-top: 1rem; }
.colophon { padding-bottom: 1.5rem; }
@media (max-width: 46rem) {
  .spread { grid-template-columns: minmax(0, 1fr); }
  .masthead { padding: .75rem 0; }
}
</style>

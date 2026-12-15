<template>
  <main class="analysis-page" :class="{ 'theme-dark': isDark, 'theme-blue': isBlue }">
    <header class="page-heading">
      <div><p class="eyebrow">NOTEBOOK / OVERVIEW</p><h1>笔记分析</h1><p>只统计你自己的记录，不读取正文内容。</p></div>
      <button type="button" class="refresh" :disabled="loading" @click="load">{{ loading ? '更新中' : '↻ 刷新' }}</button>
    </header>
    <p v-if="error" class="error" role="alert">{{ error }} <button @click="load">重试</button></p>
    <template v-else-if="data">
      <section class="metrics" aria-label="汇总">
        <article><span>当前笔记</span><strong>{{ data.total }}</strong><small>仍在笔记列表中</small></article>
        <article><span>回收站</span><strong>{{ data.trash }}</strong><small>可恢复的记录</small></article>
        <article><span>近 7 日新增</span><strong>{{ weekTotal }}</strong><small>{{ data.days[0]?.day }} — {{ data.days[6]?.day }}</small></article>
      </section>
      <section class="details">
        <article class="report">
          <div class="section-heading"><div><p class="eyebrow">LAST 7 DAYS</p><h2>记录节奏</h2></div><span>按创建日期</span></div>
          <div class="chart" role="img" :aria-label="chartLabel">
            <div v-for="item in data.days" :key="item.day" class="bar-column">
              <strong>{{ item.count }}</strong><div class="bar-track"><i :style="{ height: `${item.count ? Math.max(item.count / maxDay * 100, 5) : 0}%` }"></i></div><span>{{ dayLabel(item.day) }}</span>
            </div>
          </div>
        </article>
        <article class="report categories">
          <div class="section-heading"><div><p class="eyebrow">BY CATEGORY</p><h2>内容归档</h2></div><span>{{ data.categories.length }} 个分组</span></div>
          <p v-if="!data.categories.length" class="empty">还没有笔记记录</p>
          <ol v-else><li v-for="(item, i) in data.categories" :key="`${item.id}-${item.name}`"><span class="rank">{{ String(i + 1).padStart(2, '0') }}</span><span class="category-name">{{ item.name }}</span><span class="count">{{ item.count }}</span><div class="track"><i :style="{ width: `${item.count / maxCategory * 100}%` }"></i></div></li></ol>
        </article>
      </section>
      <p class="footnote">统计范围：当前账户。近 7 日按笔记创建时间计算；回收站记录不计入分类和新增趋势。</p>
    </template>
    <div v-else class="loading" aria-live="polite">正在读取笔记数据…</div>
  </main>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { getNoteAnalytics } from '@/api/analytics'

const data = ref(null)
const loading = ref(false)
const error = ref('')

// 检测当前主题
const isDark = computed(() => document.documentElement.classList.contains('dark') && !document.documentElement.classList.contains('blue'))
const isBlue = computed(() => document.documentElement.classList.contains('blue'))

const weekTotal = computed(() => (data.value?.days || []).reduce((sum, item) => sum + item.count, 0))
const maxDay = computed(() => Math.max(1, ...(data.value?.days || []).map(item => item.count)))
const maxCategory = computed(() => Math.max(1, ...(data.value?.categories || []).map(item => item.count)))
const chartLabel = computed(() => (data.value?.days || []).map(item => `${item.day}，${item.count} 篇`).join('；'))
function dayLabel(day) { return day.slice(5).replace('-', '/') }
async function load() {
  loading.value = true; error.value = ''
  try { data.value = await getNoteAnalytics() } catch { error.value = '暂时无法读取分析数据，请检查连接后重试。' }
  finally { loading.value = false }
}
onMounted(load)
</script>

<style scoped>
.analysis-page{--ink:#17344b;--muted:#60727c;--line:#d9dfdc;--accent:#26706d;min-height:100%;padding:40px clamp(20px,5vw,68px);color:var(--ink);background:#f5f5f0}.page-heading,.section-heading{display:flex;justify-content:space-between;align-items:flex-end;gap:16px}.page-heading{padding-bottom:25px;border-bottom:1px solid var(--ink)}.eyebrow{margin:0 0 8px;color:var(--accent);font-size:12px;font-weight:700;letter-spacing:1.2px}.page-heading h1{margin:0;font-family:'Noto Serif SC','Songti SC',serif;font-size:34px}.page-heading p:last-child,.section-heading>span,.footnote{color:var(--muted);font-size:14px}.refresh,.error button{border:1px solid var(--ink);background:transparent;color:var(--ink);padding:10px 16px;cursor:pointer}.refresh:disabled{opacity:.55}.metrics{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-bottom:1px solid var(--line)}.metrics article{display:grid;grid-template-columns:1fr auto;align-items:baseline;padding:24px 18px 23px 0;border-right:1px solid var(--line)}.metrics article+article{padding-left:24px}.metrics article:last-child{border:0}.metrics span{color:var(--muted);font-size:14px}.metrics strong{grid-column:2;grid-row:1/3;font-family:Georgia,serif;font-size:42px;font-weight:400}.metrics small{color:var(--muted);font-size:12px}.details{display:grid;grid-template-columns:1.3fr 1fr;gap:28px;padding-top:30px}.report{min-width:0;padding:22px 24px;border:1px solid var(--line);background:#fffefa}.section-heading{align-items:center;padding-bottom:17px;border-bottom:1px solid var(--line)}.section-heading h2{margin:0;font-family:'Noto Serif SC','Songti SC',serif;font-size:21px}.chart{height:225px;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px;padding-top:18px}.bar-column{display:grid;grid-template-rows:20px 1fr 24px;justify-items:center;gap:7px;color:var(--muted);font-size:12px}.bar-column strong{font-weight:500;color:var(--ink)}.bar-track{width:min(34px,70%);height:100%;display:flex;align-items:flex-end;background:#f0f1ed}.bar-track i{width:100%;background:var(--accent);transition:height .25s}.categories ol{list-style:none;margin:0;padding:8px 0}.categories li{display:grid;grid-template-columns:32px minmax(0,1fr) auto;gap:10px;align-items:center;padding:11px 0}.rank{color:#87969a;font:13px Georgia,serif}.category-name{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.count{font-variant-numeric:tabular-nums}.track{grid-column:2/4;height:3px;background:#eef0ec}.track i{display:block;height:100%;background:var(--accent)}.empty,.loading{padding:35px 0;color:var(--muted)}.footnote{margin-top:20px}.error{padding:18px;background:#fff3ef;color:#9d402f}.error button{margin-left:12px;border-color:#9d402f;color:#9d402f}

/* 暗色主题适配 - 使用组件class */
.analysis-page.theme-dark{--ink:#e5e5e5 !important;--muted:#a8a8a8 !important;--line:#3c3c3c !important;--accent:#6cb8b5 !important;background:var(--bg-color) !important;color:var(--text-color) !important}
.analysis-page.theme-dark .report{background:var(--card-bg-color) !important;border-color:var(--border-color) !important}
.analysis-page.theme-dark .bar-track{background:rgba(255,255,255,0.05) !important}
.analysis-page.theme-dark .track{background:rgba(255,255,255,0.05) !important}
.analysis-page.theme-dark .error{background:rgba(245,108,108,0.1) !important;color:#f56c6c !important}
.analysis-page.theme-dark .error button{border-color:#f56c6c !important;color:#f56c6c !important}
.analysis-page.theme-dark .refresh{border-color:var(--border-color) !important;color:var(--text-color) !important}
.analysis-page.theme-dark .page-heading{border-bottom-color:var(--border-color) !important}
.analysis-page.theme-dark .metrics{border-bottom-color:var(--border-color) !important}
.analysis-page.theme-dark .metrics article{border-right-color:var(--border-color) !important}
.analysis-page.theme-dark .section-heading{border-bottom-color:var(--border-color) !important}

/* 护眼蓝主题适配 - 使用组件class */
.analysis-page.theme-blue{--ink:#d4e4f0 !important;--muted:#8fa8bd !important;--line:#3e5566 !important;--accent:#7cb8d8 !important;background:var(--bg-color) !important;color:var(--text-color) !important}
.analysis-page.theme-blue .report{background:var(--card-bg-color) !important;border-color:var(--border-color) !important}
.analysis-page.theme-blue .bar-track{background:rgba(124,184,216,0.08) !important}
.analysis-page.theme-blue .track{background:rgba(124,184,216,0.08) !important}
.analysis-page.theme-blue .error{background:rgba(245,108,108,0.1) !important;color:#f56c6c !important}
.analysis-page.theme-blue .error button{border-color:#f56c6c !important;color:#f56c6c !important}
.analysis-page.theme-blue .refresh{border-color:var(--border-color) !important;color:var(--text-color) !important}
.analysis-page.theme-blue .page-heading{border-bottom-color:var(--border-color) !important}
.analysis-page.theme-blue .metrics{border-bottom-color:var(--border-color) !important}
.analysis-page.theme-blue .metrics article{border-right-color:var(--border-color) !important}
.analysis-page.theme-blue .section-heading{border-bottom-color:var(--border-color) !important}

/* 暗色主题适配 - 使用html class (备用) */
:global(html.dark) .analysis-page{--ink:#e5e5e5 !important;--muted:#a8a8a8 !important;--line:#3c3c3c !important;--accent:#6cb8b5 !important;background:var(--bg-color) !important;color:var(--text-color) !important}
:global(html.dark) .report{background:var(--card-bg-color) !important;border-color:var(--border-color) !important}
:global(html.dark) .bar-track{background:rgba(255,255,255,0.05) !important}
:global(html.dark) .track{background:rgba(255,255,255,0.05) !important}
:global(html.dark) .error{background:rgba(245,108,108,0.1) !important;color:#f56c6c !important}
:global(html.dark) .error button{border-color:#f56c6c !important;color:#f56c6c !important}
:global(html.dark) .refresh{border-color:var(--border-color) !important;color:var(--text-color) !important}
:global(html.dark) .page-heading{border-bottom-color:var(--border-color) !important}
:global(html.dark) .metrics{border-bottom-color:var(--border-color) !important}
:global(html.dark) .metrics article{border-right-color:var(--border-color) !important}
:global(html.dark) .section-heading{border-bottom-color:var(--border-color) !important}

/* 护眼蓝主题适配 - 使用html class (备用) */
:global(html.blue) .analysis-page{--ink:#d4e4f0 !important;--muted:#8fa8bd !important;--line:#3e5566 !important;--accent:#7cb8d8 !important;background:var(--bg-color) !important;color:var(--text-color) !important}
:global(html.blue) .report{background:var(--card-bg-color) !important;border-color:var(--border-color) !important}
:global(html.blue) .bar-track{background:rgba(124,184,216,0.08) !important}
:global(html.blue) .track{background:rgba(124,184,216,0.08) !important}
:global(html.blue) .error{background:rgba(245,108,108,0.1) !important;color:#f56c6c !important}
:global(html.blue) .error button{border-color:#f56c6c !important;color:#f56c6c !important}
:global(html.blue) .refresh{border-color:var(--border-color) !important;color:var(--text-color) !important}
:global(html.blue) .page-heading{border-bottom-color:var(--border-color) !important}
:global(html.blue) .metrics{border-bottom-color:var(--border-color) !important}
:global(html.blue) .metrics article{border-right-color:var(--border-color) !important}
:global(html.blue) .section-heading{border-bottom-color:var(--border-color) !important}
:global(html.blue) .error{background:rgba(245,108,108,0.1);color:#f56c6c}
:global(html.blue) .error button{border-color:#f56c6c;color:#f56c6c}
:global(html.blue) .refresh{border-color:var(--border-color);color:var(--text-color)}

@media(max-width:760px){.analysis-page{padding:24px 18px}.details{grid-template-columns:1fr;gap:16px}.metrics article{display:flex;flex-direction:column;align-items:flex-start;gap:7px;padding-right:10px}.metrics article+article{padding-left:14px}.metrics strong{font-size:34px}.chart{gap:5px}}
</style>

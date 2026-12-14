<template>
  <div class="note-list-page">
    <header class="page-header">
      <div><h2>我的笔记</h2><el-tag v-if="filterTag" closable @close="clearTagFilter">标签：{{ filterTag }}</el-tag></div>
      <el-button type="primary" :icon="Plus" @click="createNote">新建笔记</el-button>
    </header>
    <form class="search-bar" role="search" @submit.prevent="handleSearch">
      <el-input v-model="searchKeyword" aria-label="搜索笔记标题或内容" placeholder="搜索笔记标题或内容" :prefix-icon="Search" clearable @clear="handleSearch">
        <template #append><el-button native-type="submit">搜索</el-button></template>
      </el-input>
    </form>
    <section v-loading="noteStore.loading" class="note-list" aria-label="笔记列表">
      <div class="list-caption"><strong>{{ keyword ? '搜索结果' : '笔记目录' }}</strong><span>{{ noteStore.total }} 篇</span></div>
      <el-empty v-if="!noteStore.hasNotes && !noteStore.loading" :description="keyword ? '没有找到匹配的笔记' : '还没有笔记'">
        <el-button v-if="keyword" @click="resetSearch">查看全部笔记</el-button>
        <el-button v-else type="primary" @click="createNote">创建笔记</el-button>
      </el-empty>
      <article v-for="note in noteStore.noteList" :key="note.noteId" class="note-row" @click="router.push(`/notes/${note.noteId}`)">
        <div class="row-header">
          <h3><router-link :to="`/notes/${note.noteId}`" @click.stop>{{ note.title || '无标题笔记' }}</router-link></h3>
          <div class="actions" @click.stop>
            <el-button text :icon="Edit" @click="router.push(`/notes/${note.noteId}/edit`)">编辑</el-button>
            <el-dropdown trigger="click" @command="handleDelete(note)">
              <el-button text :icon="MoreFilled" aria-label="更多笔记操作" />
              <template #dropdown><el-dropdown-menu><el-dropdown-item command="delete" :icon="Delete">删除</el-dropdown-item></el-dropdown-menu></template>
            </el-dropdown>
          </div>
        </div>
        <p class="note-content">{{ stripHtml(note.content) || '暂无内容' }}</p>
        <div class="note-meta">
          <span>更新于 {{ dayjs(note.updatedAt).format('YYYY-MM-DD HH:mm') }}</span>
          <el-tag v-if="note.categoryId" size="small" type="info">{{ categoryStore.getCategoryName(note.categoryId) }}</el-tag>
          <template v-if="note.tags">
            <el-tag v-for="(tag, i) in note.tags.split(',').slice(0, 3)" :key="i" size="small" effect="plain">{{ tag.trim() }}</el-tag>
            <span v-if="note.tags.split(',').length > 3">+{{ note.tags.split(',').length - 3 }}</span>
          </template>
        </div>
      </article>
    </section>
    <div v-if="noteStore.hasNotes" class="pagination">
      <el-pagination v-model:current-page="currentPage" v-model:page-size="pageSize" :total="noteStore.total" :page-sizes="[10, 20, 50, 100]" layout="total, sizes, prev, pager, next, jumper" />
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useNoteStore, useCategoryStore } from '@/store'
import { stripHtml } from '@/utils/content'
import { ElMessageBox } from 'element-plus'
import { Plus, Search, MoreFilled, Edit, Delete } from '@element-plus/icons-vue'
import dayjs from 'dayjs'

const router = useRouter()
const route = useRoute()
const noteStore = useNoteStore()
const categoryStore = useCategoryStore()
const searchKeyword = ref('')
const keyword = ref('')
const filterTag = computed(() => route.query.tag)
const currentPage = ref(1)
const pageSize = ref(10)
const loadNotes = () => keyword.value
  ? noteStore.searchNotes(keyword.value, currentPage.value, pageSize.value)
  : noteStore.fetchNoteList(currentPage.value, pageSize.value)
onMounted(loadNotes)
watch([currentPage, pageSize], loadNotes)
const handleSearch = () => {
  keyword.value = searchKeyword.value.trim()
  if (currentPage.value === 1) loadNotes()
  else currentPage.value = 1
}
const resetSearch = () => {
  searchKeyword.value = ''
  handleSearch()
}
const clearTagFilter = () => {
  router.push('/notes')
  resetSearch()
}
const createNote = () => router.push('/notes/create')
const handleDelete = async (note) => {
  try {
    await ElMessageBox.confirm(`确定要删除笔记「${note.title}」吗？`, '删除确认', {
      confirmButtonText: '确定', cancelButtonText: '取消', type: 'warning'
    })
  } catch { return }
  await noteStore.deleteNote(note.noteId)
  if (keyword.value) await loadNotes()
  if (!noteStore.hasNotes && currentPage.value > 1) currentPage.value--
}
</script>

<style scoped>
.note-list-page { max-width: 1040px; margin-inline: auto; padding: clamp(18px, 4vw, 52px); color: var(--ink, var(--text-color)); }
.page-header, .row-header, .list-caption { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
.page-header h2 { margin: 0; font: 600 clamp(1.5rem, 3vw, 2rem)/1.4 Georgia, 'Songti SC', SimSun, serif; }
.page-header .el-tag { margin-top: 6px; }
.search-bar { margin: 20px 0; }
.note-list { min-height: 180px; background: var(--card-bg-color); border: 1px solid var(--border-color); border-radius: 6px; }
.list-caption, .note-row { padding-inline: clamp(12px, 3vw, 30px); }
.list-caption { padding-block: 12px; font-size: .85rem; color: var(--text-color-secondary); }
.note-row { border-top: 1px solid var(--border-color); padding-block: 16px; cursor: pointer; }
.note-row:hover, .note-row:focus-within { background: var(--wash); }
.row-header h3 { min-width: 0; margin: 0; font-size: 1.1rem; line-height: 1.45; overflow-wrap: anywhere; }
.row-header a { color: inherit; text-decoration: none; }
.row-header a:hover { text-decoration: underline; }
.actions { display: flex; align-items: center; flex-shrink: 0; }
.actions .el-button { padding-inline: 8px; color: var(--ink); }
.note-content { margin: 6px 0 12px; color: var(--text-color-secondary); line-height: 1.7; display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; overflow: hidden; overflow-wrap: anywhere; }
.note-meta { display: flex; align-items: center; flex-wrap: wrap; gap: 6px 10px; font-size: .8rem; color: var(--text-color-secondary); font-variant-numeric: tabular-nums; }
.note-meta .el-tag { max-width: 100%; }
.note-meta :deep(.el-tag__content) { overflow: hidden; text-overflow: ellipsis; }
.pagination { margin-top: 18px; }
.pagination :deep(.el-pagination) { flex-wrap: wrap; gap: 6px; white-space: normal; }
@media (max-width: 600px) {
  .note-list-page { padding: 18px 12px; }
  .row-header { align-items: flex-start; gap: 4px; }
  .actions .el-button { padding-inline: 5px; }
  .pagination { overflow-x: auto; }
}
</style>

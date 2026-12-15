<template>
  <div class="main-layout">
    <el-header class="main-header">
      <div class="brand">
        <el-button class="mobile-menu-btn" :icon="Menu" text aria-label="切换导航" aria-controls="workspace-nav" :aria-expanded="showSidebar" @click="showSidebar = !showSidebar" />
        <img src="/logo.svg" width="32" height="32" alt="" />
        <strong class="logo-text">云笔记</strong><span class="workspace-label">个人工作区</span>
      </div>
      <el-dropdown @command="handleCommand">
        <button class="user-info" type="button" aria-label="账户菜单">
          <el-avatar :size="32" :src="getAvatarUrl(userStore.avatar)" :icon="userStore.avatar ? undefined : UserFilled" />
          <span class="username">{{ userStore.username }}</span><el-icon><ArrowDown /></el-icon>
        </button>
        <template #dropdown>
          <el-dropdown-menu>
            <el-dropdown-item command="profile" :icon="User">个人信息</el-dropdown-item>
            <el-dropdown-item command="settings" :icon="Setting">设置</el-dropdown-item>
            <el-dropdown-item divided command="logout" :icon="SwitchButton">退出登录</el-dropdown-item>
          </el-dropdown-menu>
        </template>
      </el-dropdown>
    </el-header>
    <SettingsDialog v-model="showSettings" />
    <el-container class="main-container">
      <div v-if="showSidebar" class="sidebar-overlay" @click="showSidebar = false"></div>
      <el-aside id="workspace-nav" width="240px" class="main-aside" :class="{ show: showSidebar }" @keydown.esc="showSidebar = false">
        <nav aria-label="工作区导航">
          <el-menu class="aside-menu" :default-active="route.path" @select="navigate">
            <el-menu-item-group v-for="group in navGroups" :key="group.title" :title="group.title">
              <el-menu-item v-for="item in group.items" :key="item.path" :index="item.path">
                <el-icon><component :is="item.icon" /></el-icon><span>{{ item.label }}</span>
              </el-menu-item>
            </el-menu-item-group>
          </el-menu>
        </nav>
        <section class="category-section">
          <div class="section-header"><strong>我的分类</strong><el-button :icon="Plus" text circle size="small" aria-label="新建分类" @click="showAddCategory" /></div>
          <p v-if="categoryStore.loading">加载中…</p>
          <template v-else-if="categoryStore.hasCategories">
            <button v-for="category in categoryStore.categoryList" :key="category.categoryId" class="category-item" type="button" @click="navigate({ path: '/notes', query: { categoryId: category.categoryId } })">
              <el-icon><Folder /></el-icon><span>{{ category.name }}</span><span class="count">{{ category.count || 0 }}</span>
            </button>
          </template>
          <p v-else>暂无分类</p>
        </section>
      </el-aside>
      <el-main class="main-content"><router-view /></el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore, useCategoryStore } from '@/store'
import { getAvatarUrl } from '@/utils/avatar'
import { ElMessageBox } from 'element-plus'
import { Document, UserFilled, ArrowDown, User, Setting, SwitchButton, Folder, Search, Plus, Delete, PriceTag, ChatLineRound, Menu, DataAnalysis } from '@element-plus/icons-vue'
import SettingsDialog from '@/components/SettingsDialog.vue'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()
const categoryStore = useCategoryStore()
const showSidebar = ref(false)
const showSettings = ref(false)
const navGroups = [
  { title: '工作区', items: [
    { path: '/notes', label: '我的笔记', icon: Document },
    { path: '/search', label: '搜索笔记', icon: Search },
    { path: '/analytics', label: '笔记分析', icon: DataAnalysis },
    { path: '/ai-assistant', label: 'AI 助手', icon: ChatLineRound }
  ] },
  { title: '资料整理', items: [
    { path: '/categories', label: '分类管理', icon: Folder },
    { path: '/tags', label: '标签管理', icon: PriceTag },
    { path: '/notes/trash', label: '回收站', icon: Delete }
  ] }
]
onMounted(() => categoryStore.fetchCategoryList())
const navigate = (target) => {
  router.push(target)
  showSidebar.value = false
}
const handleCommand = (command) => {
  if (command === 'profile') navigate('/profile')
  if (command === 'settings') showSettings.value = true
  if (command === 'logout') {
    ElMessageBox.confirm('确定要退出登录吗？', '提示', {
      confirmButtonText: '确定', cancelButtonText: '取消', type: 'warning'
    }).then(() => {
      userStore.logout()
      router.push('/login')
    }).catch(() => {})
  }
}
const showAddCategory = () => {
  ElMessageBox.prompt('请输入分类名称', '新建分类', {
    confirmButtonText: '确定', cancelButtonText: '取消', inputPattern: /\S+/, inputErrorMessage: '分类名称不能为空'
  }).then(({ value }) => categoryStore.createCategory({ name: value })).catch(() => {})
}
</script>

<style scoped>
.main-layout {
  --paper: color-mix(in srgb, var(--bg-color) 90%, #e9debf);
  --ink: color-mix(in srgb, var(--text-color) 70%, #345e83);
  --wash: color-mix(in srgb, var(--ink) 8%, var(--card-bg-color));
  height: 100vh; height: 100dvh; display: flex; flex-direction: column; color: var(--ink);
}
.main-header, .brand, .user-info, .section-header, .category-item { display: flex; align-items: center; }
.main-header { height: 60px; justify-content: space-between; border-bottom: 1px solid var(--border-color); background: var(--card-bg-color); }
.brand, .user-info { gap: 10px; }
.logo-text { font-size: 1.2rem; }
.workspace-label { border-left: 1px solid var(--border-color); padding-left: 12px; color: var(--text-color-secondary); font-size: .85rem; }
.user-info, .category-item { background: none; border: 0; font: inherit; color: var(--text-color-secondary); cursor: pointer; }
.user-info { padding: 4px 8px; border-radius: 5px; }
.user-info:hover, .category-item:hover { background: var(--wash); }
.main-container { min-height: 0; overflow: hidden; }
.main-aside { padding: 12px; border-right: 1px solid var(--border-color); background: var(--card-bg-color); overflow-y: auto; }
.aside-menu { border: 0; --el-menu-bg-color: transparent; --el-menu-text-color: var(--text-color); --el-menu-hover-bg-color: var(--wash); --el-menu-item-height: 40px; }
.aside-menu :deep(.el-menu-item-group__title), .section-header { color: var(--text-color-secondary); font-size: .8rem; font-weight: 600; }
.aside-menu :deep(.el-menu-item-group__title) { padding-top: 16px; }
.aside-menu :deep(.el-menu-item.is-active) { background: var(--wash); color: var(--ink); box-shadow: inset 3px 0 var(--ink); font-weight: 600; }
.category-section { margin-top: 20px; padding: 12px 8px; border-top: 1px solid var(--border-color); }
.section-header { justify-content: space-between; }
.category-item { gap: 8px; width: 100%; padding: 8px; text-align: left; font-size: .9rem; }
.category-item span { overflow-wrap: anywhere; }
.category-item .count { margin-left: auto; color: var(--text-color-secondary); font-size: 0.85rem; font-weight: normal; }
.category-section p { color: var(--text-color-secondary); font-size: .85rem; }
.main-content { min-width: 0; padding: 0; overflow: auto; background: var(--paper); }
.mobile-menu-btn, .sidebar-overlay { display: none; }
@media (max-width: 768px) {
  .mobile-menu-btn { display: inline-flex; }
  .username, .workspace-label { display: none; }
  .main-header { padding-inline: 12px; }
  .sidebar-overlay { display: block; position: fixed; inset: 60px 0 0; background: rgb(15 30 45 / 38%); z-index: 998; }
  .main-aside { position: fixed; inset: 60px auto 0 0; max-width: 85vw; z-index: 999; transform: translateX(-100%); visibility: hidden; }
  .main-aside.show { transform: none; visibility: visible; }
}
</style>

<template>
  <div class="ai-assistant-page">
    <header>
      <h2>🤖 AI 学习助手</h2>
      <div>
        <el-button :icon="Setting" @click="showSettings = true">设置</el-button>
        <el-button :icon="Delete" :disabled="loading" @click="clearMessages">清空对话</el-button>
      </div>
    </header>
    <main ref="messageContainer" class="message-list">
      <section v-if="!messages.length" class="welcome-section">
        <el-icon :size="72" color="#409EFF"><ChatLineRound /></el-icon>
        <h2>👋 你好！我是 AI 学习助手</h2>
        <p>我可以帮你解答编程和技术问题。</p>
        <h3>💡 试试这些问题</h3>
        <div class="question-grid">
          <el-card v-for="question in quickQuestions" :key="question" shadow="hover" @click="askQuestion(question)">{{ question }}</el-card>
        </div>
        <el-alert v-if="!settings.apiKey || !settings.model" type="warning" :closable="false">
          请在设置中填写所选供应商的 API Key 和聊天模型 ID。
          <el-link type="primary" @click="showSettings = true">打开设置</el-link>
        </el-alert>
      </section>
      <article v-for="(msg, index) in messages" :key="index" :class="['message-item', msg.role]">
        <div class="message-bubble">
          <small>{{ msg.role === 'user' ? '你' : 'AI 助手' }} · {{ msg.time }}</small>
          <div class="message-content" v-html="formatMessage(msg.content)"></div>
        </div>
      </article>
      <p v-if="loading" role="status">AI 助手正在回复…</p>
    </main>
    <footer>
      <el-input v-model="inputMessage" type="textarea" :rows="3" placeholder="输入你的问题…" @keydown.enter.exact.prevent="sendMessage" />
      <div class="input-actions"><small>Enter 发送 / Shift+Enter 换行</small>
        <el-button type="primary" :icon="Promotion" :loading="loading" :disabled="!inputMessage.trim()" @click="sendMessage">发送</el-button>
      </div>
    </footer>
    <AISettings v-model:open="showSettings" :settings="settings" @saved="settings = $event" />
  </div>
</template>

<script setup>
import { nextTick, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { ChatLineRound, Delete, Promotion, Setting } from '@element-plus/icons-vue'
import { marked } from 'marked'
import AISettings from './AISettings.vue'
import { activeProvider, chat, profile } from '@/utils/aiProviders'
import { chatWithAI } from '@/api/ai'

const settings = ref(profile(localStorage, activeProvider(localStorage)))
const showSettings = ref(false)
const messages = ref([])
const inputMessage = ref('')
const messageContainer = ref(null)
const loading = ref(false)
const quickQuestions = ['什么是 Vue 3 的 Composition API？', '解释一下 JavaScript 闭包', 'Spring Boot 如何连接 MySQL 数据库？', 'MySQL 索引优化有哪些技巧？', 'CSS Flexbox 和 Grid 的区别？', 'Git 常用命令有哪些？']

function askQuestion(question) {
  inputMessage.value = question
  sendMessage()
}

function addMessage(role, content) {
  const time = new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
  messages.value.push({ role, content, time })
  nextTick(() => messageContainer.value?.scrollTo(0, messageContainer.value.scrollHeight))
}

async function sendMessage() {
  const content = inputMessage.value.trim()
  if (loading.value || !content) return
  if (!settings.value.apiKey || !settings.value.model) {
    showSettings.value = true
    return
  }
  inputMessage.value = ''
  loading.value = true
  addMessage('user', content)
  const history = [
    { role: 'system', content: '你是一个友好的学习助手，专门帮助用户理解编程和技术知识。请用简洁、清晰的中文回答问题，并在适当时提供代码示例。' },
    ...messages.value.slice(-6).map(({ role, content }) => ({ role, content }))
  ]
  try {
    addMessage('assistant', await chat({ ...settings.value }, history, chatWithAI))
  } catch (error) {
    ElMessage.error(`AI 调用失败：${error.message}`)
  } finally {
    loading.value = false
  }
}

function clearMessages() {
  ElMessageBox.confirm('确定要清空所有对话记录吗？', '提示', { type: 'warning' })
    .then(() => { messages.value = [] }).catch(() => {})
}

function formatMessage(content) {
  return marked.parse(content)
}
</script>

<style scoped>
.ai-assistant-page { height: 100%; display: flex; flex-direction: column; background: #f5f7fa; }
header, footer { background: white; padding: 16px 24px; }
header, .input-actions { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
header h2 { margin: 0; color: #303133; }
.message-list { flex: 1; overflow-y: auto; padding: 24px; }
.welcome-section { max-width: 900px; margin: auto; text-align: center; padding: 40px 20px; }
.question-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 16px; margin: 24px 0; }
.question-grid .el-card { cursor: pointer; }
.message-item { display: flex; margin-bottom: 24px; }
.message-item.user { justify-content: flex-end; }
.message-bubble { max-width: 75%; padding: 16px; border-radius: 12px; background: white; box-shadow: 0 2px 8px #0001; }
.user .message-bubble { background: #595aae; color: white; }
.message-content { overflow-wrap: anywhere; line-height: 1.7; }
.message-content :deep(pre) { padding: 12px; overflow-x: auto; background: #8881; }
.input-actions { margin-top: 12px; color: #606266; }
@media (max-width: 768px) { .message-bubble { max-width: 90%; } header { flex-wrap: wrap; } }
</style>

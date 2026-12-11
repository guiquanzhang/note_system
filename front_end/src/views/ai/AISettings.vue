<template>
  <el-dialog :model-value="open" title="AI 助手设置" width="min(600px, 95vw)" @update:model-value="$emit('update:open', $event)">
    <el-form label-width="100px" @submit.prevent="save">
      <el-form-item label="供应商">
        <el-select :model-value="draft.provider" @change="selectProvider">
          <el-option v-for="(info, id) in providers" :key="id" :label="info.name" :value="id" />
        </el-select>
      </el-form-item>
      <el-form-item label="API Key">
        <el-input v-model="draft.apiKey" type="password" show-password placeholder="输入所选供应商的 API Key" />
      </el-form-item>
      <el-form-item label="模型 ID">
        <el-autocomplete v-model="draft.model" :fetch-suggestions="suggest" placeholder="选择目录中的模型，或输入完整聊天模型 ID" style="width: 100%" />
        <el-button v-if="info.models" link type="primary" :loading="loading" @click="refresh">获取官方模型列表</el-button>
        <el-link :href="info.catalog" target="_blank" rel="noopener noreferrer">打开官方模型目录</el-link>
        <span v-if="notice" role="status">{{ notice }}</span>
      </el-form-item>
      <p>请确认模型支持聊天。可用权限、额度和价格以供应商账号为准。</p>
    </el-form>
    <template #footer>
      <el-button @click="$emit('update:open', false)">取消</el-button>
      <el-button type="primary" @click="save">保存</el-button>
    </template>
  </el-dialog>
</template>

<script setup>
import { computed, reactive, ref, watch } from 'vue'
import { ElMessage } from 'element-plus'
import { providers, profile, listModels, saveProfile } from '@/utils/aiProviders'

const props = defineProps({ open: Boolean, settings: { type: Object, required: true } })
const emit = defineEmits(['update:open', 'saved'])
const draft = reactive({ ...props.settings })
const info = computed(() => providers[draft.provider])
const models = ref([])
const notice = ref('')
const loading = ref(false)
let request

function resetCatalog() {
  request?.abort()
  models.value = []
  notice.value = ''
  loading.value = false
}
watch(() => props.open, open => {
  resetCatalog()
  if (open) Object.assign(draft, props.settings)
})
watch(() => draft.apiKey, resetCatalog, { flush: 'sync' })
function selectProvider(provider) {
  resetCatalog()
  Object.assign(draft, profile(localStorage, provider))
}
async function refresh() {
  resetCatalog()
  request = new AbortController()
  const { signal } = request
  loading.value = true
  try {
    const result = await listModels({ ...draft, apiKey: draft.apiKey.trim() }, signal)
    if (signal.aborted) return
    models.value = result
    notice.value = result.length ? `已获取 ${result.length} 个模型，点击输入框选择。` : '目录为空，请手输模型 ID。'
  } catch {
    if (!signal.aborted) notice.value = '获取失败，请检查密钥、查看官方目录或手输模型 ID。'
  } finally {
    if (!signal.aborted) loading.value = false
  }
}
function suggest(query, done) {
  done(models.value.filter(id => id.toLowerCase().includes(query.toLowerCase())).map(value => ({ value })))
}
function save() {
  const value = { provider: draft.provider, apiKey: draft.apiKey.trim(), model: draft.model.trim() }
  if (value.apiKey && !value.model) return ElMessage.warning('请选择或输入模型 ID')
  saveProfile(localStorage, value)
  emit('saved', value)
  emit('update:open', false)
  ElMessage.success('设置已保存')
}
</script>

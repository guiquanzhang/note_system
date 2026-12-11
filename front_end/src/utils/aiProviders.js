export const providers = {
  groq: { name: 'Groq', catalog: 'https://console.groq.com/docs/models', models: 'https://api.groq.com/openai/v1/models' },
  zhipu: { name: '智谱 AI', catalog: 'https://open.bigmodel.cn/modelcenter/square' },
  siliconflow: { name: '硅基流动', catalog: 'https://cloud.siliconflow.cn/models', models: 'https://api.siliconflow.cn/v1/models?type=text&sub_type=chat' },
  cohere: { name: 'Cohere', catalog: 'https://docs.cohere.com/docs/models', models: 'https://api.cohere.com/v1/models?endpoint=chat' },
  huggingface: { name: 'Hugging Face', catalog: 'https://huggingface.co/inference/models', models: 'https://router.huggingface.co/v1/models' }
}

export function activeProvider(storage) {
  const provider = storage.getItem('ai_provider')
  return Object.hasOwn(providers, provider) ? provider : 'groq'
}

export function profile(storage, provider) {
  if (!Object.hasOwn(providers, provider)) throw new Error('不支持的供应商')
  const saved = storage.getItem(`ai_profile_${provider}`)
  if (saved !== null) {
    try {
      const { apiKey, model } = JSON.parse(saved)
      if (typeof apiKey === 'string' && typeof model === 'string') return { provider, apiKey, model }
    } catch { /* 损坏的配置需要重新填写。 */ }
  } else if (storage.getItem('ai_provider') === provider) {
    return { provider, apiKey: storage.getItem('ai_api_key') || '', model: storage.getItem('ai_model') || '' }
  }
  return { provider, apiKey: '', model: '' }
}

export function saveProfile(storage, { provider, apiKey, model }) {
  if (!Object.hasOwn(providers, provider)) throw new Error('不支持的供应商')
  const previous = storage.getItem('ai_provider')
  if (Object.hasOwn(providers, previous) && storage.getItem(`ai_profile_${previous}`) === null) {
    storage.setItem(`ai_profile_${previous}`, JSON.stringify(profile(storage, previous)))
  }
  storage.setItem(`ai_profile_${provider}`, JSON.stringify({ apiKey, model }))
  storage.removeItem('ai_api_key')
  storage.removeItem('ai_model')
  storage.setItem('ai_provider', provider)
}

export async function listModels({ provider, apiKey }, signal) {
  const url = providers[provider]?.models
  if (!url) throw new Error('请查看官方模型目录')
  const response = await fetch(url, { signal, redirect: 'error', headers: apiKey ? { Authorization: `Bearer ${apiKey}` } : {} })
  if (!response.ok) throw new Error(`目录请求失败（HTTP ${response.status}）`)
  const body = await response.json()
  const ids = provider === 'cohere' ? body.models?.map(model => model.name) : body.data?.map(model => model.id)
  return (ids || []).filter(id => typeof id === 'string' && id.length > 0)
}

export async function chat({ provider, apiKey, model }, messages, proxy) {
  let content
  if (['groq', 'zhipu', 'siliconflow'].includes(provider)) {
    const reply = await proxy({ provider, apiKey, model, messages })
    content = reply?.content // request.js 已解包 Result.data
  } else {
    const urls = { cohere: 'https://api.cohere.com/v2/chat', huggingface: 'https://router.huggingface.co/v1/chat/completions' }
    if (!Object.hasOwn(urls, provider)) throw new Error('不支持的供应商')
    const response = await fetch(urls[provider], {
      method: 'POST', redirect: 'error', headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${apiKey}` },
      body: JSON.stringify({ model, messages })
    })
    if (!response.ok) throw new Error(`聊天请求失败（HTTP ${response.status}）`)
    const reply = await response.json()
    content = provider === 'cohere' ? reply.message?.content?.map(part => part.text).join('') : reply.choices?.[0]?.message?.content
  }
  if (typeof content !== 'string' || !content.trim()) throw new Error('模型没有返回文本回复')
  return content
}

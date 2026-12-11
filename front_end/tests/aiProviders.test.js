import test from 'node:test'
import assert from 'node:assert/strict'
import { activeProvider, profile, saveProfile, chat, listModels } from '../src/utils/aiProviders.js'

function storage(values) {
  const entries = new Map(Object.entries(values))
  return { getItem: k => entries.get(k) ?? null, setItem: (k, v) => entries.set(k, v), removeItem: k => entries.delete(k) }
}

test('旧密钥和手输模型只属于原供应商，保存另一家后可切回', () => {
  const db = storage({ ai_provider: 'groq', ai_api_key: 'old', ai_model: 'old/custom' })
  const original = profile(db, activeProvider(db))
  assert.equal(original.model, 'old/custom')
  assert.equal(profile(db, 'cohere').apiKey, '')
  saveProfile(db, { provider: 'cohere', apiKey: 'new', model: 'other' })
  assert.equal(db.getItem('ai_api_key'), null)
  assert.equal(profile(db, activeProvider(db)).apiKey, 'new')
  assert.deepEqual(profile(db, 'groq'), original)
})

test('未知供应商的旧密钥不进入默认配置', () => {
  const db = storage({ ai_provider: 'unknown', ai_api_key: 'old' })
  assert.equal(profile(db, activeProvider(db)).apiKey, '')
})

test('后端回复只解包一次，空回复触发错误', async () => {
  const config = { provider: 'groq', model: 'custom', apiKey: 'example' }
  const history = [{ role: 'user', content: '你好' }]
  assert.equal(await chat(config, history, async request => {
    assert.deepEqual(request, { ...config, messages: history })
    return { content: '回复' }
  }), '回复')
  await assert.rejects(chat(config, history, async () => ({})), /文本回复/)
})

test('目录和直连聊天使用对应供应商的协议', async t => {
  const fetch = t.mock.method(globalThis, 'fetch')
  for (const [provider, host, reply] of [
    ['cohere', 'api.cohere.com', { message: { content: [{ text: '回复' }] } }],
    ['huggingface', 'router.huggingface.co', { choices: [{ message: { content: '回复' } }] }]
  ]) {
    const config = { provider, model: 'custom', apiKey: provider }
    fetch.mock.mockImplementation(async (url, options) => {
      assert.equal(new URL(url).hostname, host)
      assert.equal(options.headers.Authorization, `Bearer ${provider}`)
      const catalog = provider === 'cohere' ? { models: [{ name: 'custom' }] } : { data: [{ id: 'custom' }] }
      return { ok: true, json: async () => options.method === 'POST' ? reply : catalog }
    })
    assert.deepEqual(await listModels(config), ['custom'])
    assert.equal(await chat(config, [], null), '回复')
  }
})

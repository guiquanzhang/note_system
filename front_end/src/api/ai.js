import request from '@/utils/request'

/**
 * AI 聊天接口
 * @param {Object} data - 请求参数
 * @param {string} data.provider - AI 提供商 (zhipu/siliconflow/groq)
 * @param {string} data.apiKey - API Key
 * @param {string} data.model - 模型名称
 * @param {Array} data.messages - 消息列表
 */
export function chatWithAI(data) {
  return request({
    url: '/ai/chat',
    method: 'post',
    data
  })
}

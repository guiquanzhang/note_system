/**
 * 处理笔记内容中的图片 URL
 * 将相对路径转换为完整的 API 地址
 */
export const processNoteContent = (content) => {
  if (!content) return ''
  
  // 生产环境使用完整后端地址,开发环境使用代理
  const apiBaseUrl = import.meta.env.VITE_API_BASE_URL || '/api'
  
  // 替换图片 src 中的相对路径为完整 URL
  // 匹配 <img src="/uploads/..."> 或 <img src="uploads/...">
  return content.replace(
    /<img([^>]*?)src=["'](?!http|data:|\/api)([^"']+)["']/gi,
    (match, attrs, src) => {
      // 如果 src 不是以 / 开头，添加 /
      const normalizedSrc = src.startsWith('/') ? src : '/' + src
      // 生产环境直接拼接完整URL,开发环境使用代理路径
      return `<img${attrs}src="${apiBaseUrl}${normalizedSrc}"`
    }
  )
}

/**
 * 去除 HTML 标签，用于内容预览
 */
export const stripHtml = (html) => {
  if (!html) return ''
  const tmp = document.createElement('div')
  tmp.innerHTML = html
  return tmp.textContent || tmp.innerText || ''
}

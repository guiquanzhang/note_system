const apiBase = (import.meta.env?.VITE_API_BASE_URL || '/api').replace(/\/+$/, '')

// 兼容旧版本写入正文的本地开发地址和原生产地址。
const legacyOrigins = new Set(['http://localhost:8080', 'http://127.0.0.1:8080', 'https://note-aprj.onrender.com'])

export function storedUploadUrl(src) {
  if (!src) return ''
  let path = src
  if (/^https?:\/\//i.test(src)) {
    if (!URL.canParse(src)) return src
    const url = new URL(src)
    const backend = new URL(apiBase, window.location.href)
    if (url.origin !== backend.origin && url.origin !== window.location.origin && !legacyOrigins.has(url.origin)) return src
    path = url.pathname + url.search + url.hash
    const prefix = backend.pathname.replace(/\/$/, '')
    if (url.origin === backend.origin && path.startsWith(prefix + '/uploads/')) path = path.slice(prefix.length)
  }
  const match = /^\/?(?:api\/)?(uploads\/.+)$/i.exec(path)
  return match ? '/' + match[1] : src
}

export function displayUploadUrl(src) {
  const path = storedUploadUrl(src)
  return path.startsWith('/uploads/') ? apiBase + path : path
}

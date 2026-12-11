import { displayUploadUrl, storedUploadUrl } from './uploadUrl.js'

function mapImages(content, resolve) {
  if (!content || !/<img\b/i.test(content)) return content || ''
  const template = document.createElement('template')
  template.innerHTML = content
  let changed = false
  for (const image of template.content.querySelectorAll('img[src]')) {
    const src = image.getAttribute('src')
    const next = resolve(src)
    if (next !== src) {
      image.setAttribute('src', next)
      changed = true
    }
  }
  return changed ? template.innerHTML : content
}

export const processNoteContent = content => mapImages(content, displayUploadUrl)
export const normalizeContent = content => mapImages(content, storedUploadUrl)

/** 去除 HTML 标签，用于内容预览 */
export const stripHtml = (html) => {
  if (!html) return ''
  const tmp = document.createElement('div')
  tmp.innerHTML = html
  return tmp.textContent || tmp.innerText || ''
}

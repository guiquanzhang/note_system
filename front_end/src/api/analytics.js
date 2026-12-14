import request from '@/utils/request'

export function getNoteAnalytics() {
  return request({ url: '/note/analytics', method: 'get' })
}

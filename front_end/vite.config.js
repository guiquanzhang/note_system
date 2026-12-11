import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { resolve } from 'path'

// 固定的旧书签在普通静态服务器上也有真实入口。
const legacyPages = ['login', 'register', 'notes', 'notes/create', 'notes/trash',
  'search', 'profile', 'categories', 'tags', 'ai-assistant']

const legacyEntries = {
  name: 'legacy-bookmark-entries',
  enforce: 'post',
  generateBundle(_, bundle) {
    const entry = bundle['index.html']
    for (const page of legacyPages) {
      this.emitFile({ type: 'asset', fileName: `${page}/index.html`, source: entry.source })
    }
  }
}

export default defineConfig({
  plugins: [vue(), legacyEntries],
  base: '/',
  resolve: {
    alias: {
      '@': resolve(__dirname, 'src')
    }
  },
  server: {
    port: 5173,
    open: true,
    proxy: {
      '/api': {
        target: 'http://localhost:8080',
        changeOrigin: true
      },
      '/uploads': {
        target: 'http://localhost:8080',
        changeOrigin: true
      }
    }
  }
})

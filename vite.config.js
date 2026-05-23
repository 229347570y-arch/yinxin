import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    proxy: {
      '/user': {
        target: 'http://localhost:80',
        changeOrigin: true,
        rewrite: (path) => path
      },
      '/monitor': {
        target: 'http://localhost:80',
        changeOrigin: true,
        rewrite: (path) => path
      },
      '/predict': {
        target: 'http://localhost:8000',
        changeOrigin: true,
        rewrite: (path) => path
      }
    }
  }
})

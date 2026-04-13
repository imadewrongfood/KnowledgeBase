import { createApp } from 'vue'
import App from './App.vue'
import router from './router'

// 引入 Element Plus UI 库和它的 CSS 样式
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
// 引入 Element Plus 的图标库
import * as ElementPlusIconsVue from '@element-plus/icons-vue'

const app = createApp(App)

// 全局注册所有图标
for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
  app.component(key, component)
}

// 挂载路由和 Element Plus
app.use(router)
app.use(ElementPlus)

app.mount('#app')
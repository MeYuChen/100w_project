import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import axios from 'axios'

// 配置 axios 基础 URL
axios.defaults.baseURL = 'http://localhost:8000'

const app = createApp(App)
app.use(router)
app.use(ElementPlus)
app.config.globalProperties.$http = axios
app.mount('#app')
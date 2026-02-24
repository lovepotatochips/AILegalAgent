// 导入createApp函数，用于创建Vue应用实例
import { createApp } from 'vue'
// 导入createPinia函数，用于创建状态管理器
import { createPinia } from 'pinia'
// 导入ElementPlus组件库（用于桌面端UI）
import ElementPlus from 'element-plus'
// 导入ElementPlus的样式文件
import 'element-plus/dist/index.css'
// 导入Vant组件库（用于移动端UI）
import Vant from 'vant'
// 导入Vant的样式文件
import 'vant/lib/index.css'
// 导入Vant的触摸模拟器（用于桌面端调试移动端交互）
import '@vant/touch-emulator'

// 导入根组件
import App from './App.vue'
// 导入路由配置
import router from './router'
// 导入全局样式
import './styles/index.css'

// 创建Vue应用实例
const app = createApp(App)

// 注册Pinia状态管理插件
app.use(createPinia())
// 注册Vue Router路由插件
app.use(router)
// 注册ElementPlus组件库
app.use(ElementPlus)
// 注册Vant组件库
app.use(Vant)

// 将应用挂载到页面上的#app元素
app.mount('#app')

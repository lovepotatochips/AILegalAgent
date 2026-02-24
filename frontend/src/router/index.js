// 导入Vue Router的创建函数和Web历史模式
import { createRouter, createWebHistory } from 'vue-router'
// 导入登录状态检查函数
import { isLoggedIn } from '@/utils/auth'

// 定义路由配置数组
const routes = [
  {
    path: '/',                            // 路由路径
    name: 'Home',                         // 路由名称
    component: () => import('@/views/Home.vue'),  // 懒加载首页组件
    meta: { title: '首页' }               // 元数据：页面标题
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
    meta: { title: '登录' }
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/Register.vue'),
    meta: { title: '注册' }
  },
  {
    path: '/chat',
    name: 'Chat',
    component: () => import('@/views/Chat.vue'),
    meta: { title: 'AI对话', requiresAuth: true }  // requiresAuth表示需要登录
  },
  {
    path: '/knowledge',
    name: 'Knowledge',
    component: () => import('@/views/Knowledge.vue'),
    meta: { title: '法律知识', requiresAuth: true }
  },
  {
    path: '/consultation',
    name: 'Consultation',
    component: () => import('@/views/Consultation.vue'),
    meta: { title: '法律咨询', requiresAuth: true }
  },
  {
    path: '/consultation-result',
    name: 'ConsultationResult',
    component: () => import('@/views/ConsultationResult.vue'),
    meta: { title: '咨询结果', requiresAuth: true }
  },
  {
    path: '/document',
    name: 'Document',
    component: () => import('@/views/Document.vue'),
    meta: { title: '法律文书', requiresAuth: true }
  },
  {
    path: '/document/:id',           // :id是动态路由参数
    name: 'DocumentDetail',
    component: () => import('@/views/DocumentDetail.vue'),
    meta: { title: '文书详情', requiresAuth: true }
  },
  {
    path: '/compliance',
    name: 'Compliance',
    component: () => import('@/views/Compliance.vue'),
    meta: { title: '合规审核', requiresAuth: true }
  },
  {
    path: '/compliance/:id',         // :id是动态路由参数
    name: 'ComplianceDetail',
    component: () => import('@/views/ComplianceDetail.vue'),
    meta: { title: '审核详情', requiresAuth: true }
  },
  {
    path: '/tools',
    name: 'Tools',
    component: () => import('@/views/Tools.vue'),
    meta: { title: '辅助工具', requiresAuth: true }
  },
  {
    path: '/profile',
    name: 'Profile',
    component: () => import('@/views/Profile.vue'),
    meta: { title: '个人中心', requiresAuth: true }
  },
  {
    path: '/:pathMatch(.*)*',         // 匹配所有未定义的路由
    name: 'NotFound',
    component: () => import('@/views/NotFound.vue')
  }
]

// 创建路由器实例
const router = createRouter({
  history: createWebHistory(),  // 使用Web历史模式（去除URL中的#）
  routes                      // 路由配置
})

// 全局前置守卫
// 在每次路由跳转前执行
router.beforeEach((to, from, next) => {
  // 设置页面标题
  document.title = to.meta.title ? `${to.meta.title} - AI法律助手` : 'AI法律助手'
  
  // 检查路由是否需要登录
  if (to.meta.requiresAuth && !isLoggedIn()) {
    // 需要登录但未登录，跳转到登录页
    // query.redirect记录原目标路径，登录后可跳转回去
    next({ name: 'Login', query: { redirect: to.fullPath } })
  } else {
    // 不需要登录或已登录，允许跳转
    next()
  }
})

// 导出路由器实例
export default router

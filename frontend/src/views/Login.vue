<!-- 登录页面组件 -->
<!-- 提供用户登录功能，包括用户名和密码输入 -->
<template>
  <div class="login page">
    <div class="login-container">
      <div class="header">
        <h1 class="title">欢迎回来</h1>
        <p class="subtitle">登录AI法律助手</p>
      </div>

      <!-- Vant表单组件，处理表单提交 -->
      <van-form @submit="handleLogin">
        <van-cell-group inset>
          <!-- 用户名输入框 -->
          <van-field
            v-model="form.username"
            name="username"
            label="用户名"
            placeholder="请输入用户名"
            :rules="[{ required: true, message: '请输入用户名' }]"
            left-icon="user-o"
          />
          <!-- 密码输入框 -->
          <van-field
            v-model="form.password"
            type="password"
            name="password"
            label="密码"
            placeholder="请输入密码"
            :rules="[{ required: true, message: '请输入密码' }]"
            left-icon="lock"
          />
        </van-cell-group>

        <div class="form-actions">
          <!-- 登录按钮 -->
          <van-button
            round
            block
            type="primary"
            native-type="submit"
            :loading="loading"
            loading-text="登录中..."
            class="submit-btn"
          >
            登录
          </van-button>
        </div>

        <div class="footer-links">
          <span @click="goToRegister">注册账号</span>
          <span class="divider">|</span>
          <span>忘记密码</span>
        </div>
      </van-form>
    </div>
  </div>
</template>

<script setup>
// 导入Vue的ref函数，用于创建响应式数据
import { ref } from 'vue'
// 导入路由相关的hooks
import { useRouter, useRoute } from 'vue-router'
// 导入Vant的轻提示组件
import { showToast } from 'vant'
// 导入用户状态管理store
import { useUserStore } from '@/store/user'

// 获取路由实例
const router = useRouter()
// 获取当前路由信息
const route = useRoute()
// 获取用户store
const userStore = useUserStore()

// 登录加载状态
const loading = ref(false)
// 登录表单数据
const form = ref({
  username: '',
  password: ''
})

// 处理登录函数
async function handleLogin() {
  // 设置加载状态为true
  loading.value = true
  try {
    // 调用store的登录方法
    await userStore.loginAction(form.value)
    // 显示成功提示
    showToast({
      type: 'success',
      message: '登录成功'
    })
    
    // 获取重定向路径，默认为首页
    const redirect = route.query.redirect || '/'
    // 跳转到目标页面
    router.push(redirect)
  // 捕获登录错误
  } catch (error) {
    // 显示错误提示
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '登录失败'
    })
  } finally {
    // 无论成功失败，都关闭加载状态
    loading.value = false
  }
}

// 跳转到注册页面函数
function goToRegister() {
  router.push('/register')
}
</script>

<style scoped>
/* 登录页面容器样式 */
.login {
  background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

/* 登录框容器样式 */
.login-container {
  width: 100%;
  max-width: 400px;
  background: white;
  border-radius: 20px;
  padding: 30px 20px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
}

/* 页面头部样式 */
.header {
  text-align: center;
  margin-bottom: 30px;
}

/* 标题样式 */
.title {
  font-size: 24px;
  font-weight: bold;
  color: #333;
  margin-bottom: 8px;
}

/* 副标题样式 */
.subtitle {
  font-size: 14px;
  color: #999;
}

/* 表单操作区样式 */
.form-actions {
  margin: 30px 0 20px;
}

/* 提交按钮样式 */
.submit-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  height: 48px;
  font-size: 16px;
  font-weight: 500;
}

/* 底部链接样式 */
.footer-links {
  text-align: center;
  font-size: 14px;
  color: #667eea;
}

/* 链接文本样式 */
.footer-links span {
  cursor: pointer;
}

/* 分隔符样式 */
.footer-links .divider {
  margin: 0 10px;
  color: #ddd;
}
</style>

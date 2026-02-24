<!-- 注册页面组件 -->
<!-- 提供用户注册功能，包括用户名、邮箱、手机号、昵称和密码输入 -->
<template>
  <div class="register page">
    <div class="register-container">
      <div class="header">
        <h1 class="title">创建账号</h1>
        <p class="subtitle">注册AI法律助手</p>
      </div>

      <!-- Vant表单组件，处理表单提交 -->
      <van-form @submit="handleRegister">
        <van-cell-group inset>
          <!-- 用户名输入框 -->
          <van-field
            v-model="form.username"
            name="username"
            label="用户名"
            placeholder="请输入用户名"
            :rules="[
              { required: true, message: '请输入用户名' },
              { pattern: /^[a-zA-Z0-9_]{3,20}$/, message: '3-20位字母、数字或下划线' }
            ]"
            left-icon="user-o"
          />
          <!-- 邮箱输入框 -->
          <van-field
            v-model="form.email"
            name="email"
            type="email"
            label="邮箱"
            placeholder="请输入邮箱"
            :rules="[{ required: true, message: '请输入邮箱' }]"
            left-icon="envelop-o"
          />
          <!-- 手机号输入框 -->
          <van-field
            v-model="form.phone"
            name="phone"
            type="tel"
            label="手机号"
            placeholder="请输入手机号"
            :rules="[
              { pattern: /^1[3-9]\d{9}$/, message: '请输入正确的手机号' }
            ]"
            left-icon="phone-o"
          />
          <!-- 昵称输入框 -->
          <van-field
            v-model="form.nickname"
            name="nickname"
            label="昵称"
            placeholder="请输入昵称"
            left-icon="smile-o"
          />
          <!-- 密码输入框 -->
          <van-field
            v-model="form.password"
            type="password"
            name="password"
            label="密码"
            placeholder="请输入密码（6-20位）"
            :rules="[
              { required: true, message: '请输入密码' },
              { min: 6, max: 20, message: '密码长度6-20位' }
            ]"
            left-icon="lock"
          />
          <!-- 确认密码输入框 -->
          <van-field
            v-model="form.confirmPassword"
            type="password"
            name="confirmPassword"
            label="确认密码"
            placeholder="请再次输入密码"
            :rules="[
              { required: true, message: '请确认密码' },
              { validator: validatePassword }
            ]"
            left-icon="lock"
          />
        </van-cell-group>

        <div class="form-actions">
          <!-- 注册按钮 -->
          <van-button
            round
            block
            type="primary"
            native-type="submit"
            :loading="loading"
            loading-text="注册中..."
            class="submit-btn"
          >
            注册
          </van-button>
        </div>

        <div class="footer-links">
          <span @click="goToLogin">已有账号？登录</span>
        </div>
      </van-form>
    </div>
  </div>
</template>

<script setup>
// 导入Vue的ref函数，用于创建响应式数据
import { ref } from 'vue'
// 导入路由相关的hooks
import { useRouter } from 'vue-router'
// 导入Vant的轻提示组件
import { showToast } from 'vant'
// 导入用户状态管理store
import { useUserStore } from '@/store/user'

// 获取路由实例
const router = useRouter()
// 获取用户store
const userStore = useUserStore()

// 注册加载状态
const loading = ref(false)
// 注册表单数据
const form = ref({
  username: '',
  email: '',
  phone: '',
  nickname: '',
  password: '',
  confirmPassword: ''
})

// 验证密码一致性函数
function validatePassword(val) {
  // 检查两次密码是否一致
  if (val !== form.value.password) {
    return '两次输入的密码不一致'
  }
  return true
}

// 处理注册函数
async function handleRegister() {
  // 设置加载状态为true
  loading.value = true
  try {
    // 从表单中移除确认密码字段
    const { confirmPassword, ...registerData } = form.value
    // 调用store的注册方法
    await userStore.registerAction(registerData)
    // 显示成功提示
    showToast({
      type: 'success',
      message: '注册成功，请登录'
    })
    // 跳转到登录页面
    router.push('/login')
  // 捕获注册错误
  } catch (error) {
    // 显示错误提示
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '注册失败'
    })
  } finally {
    // 无论成功失败，都关闭加载状态
    loading.value = false
  }
}

// 跳转到登录页面函数
function goToLogin() {
  router.push('/login')
}
</script>

<style scoped>
/* 注册页面容器样式 */
.register {
  background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

/* 注册框容器样式 */
.register-container {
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
</style>

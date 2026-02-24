<template>
  <div class="not-found page">
    <div class="content">
      <div class="icon">🔍</div>
      <h1 class="title">404</h1>
      <p class="message">页面不存在</p>
      <van-button type="primary" round @click="goHome" class="home-btn">
        返回首页
      </van-button>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

function goHome() {
  router.push('/')
}
</script>

<style scoped>
.not-found {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f5f5f5;
}

.content {
  text-align: center;
  padding: 20px;
}

.icon {
  font-size: 80px;
  margin-bottom: 20px;
}

.title {
  font-size: 60px;
  font-weight: bold;
  color: #667eea;
  margin-bottom: 16px;
}

.message {
  font-size: 16px;
  color: #999;
  margin-bottom: 30px;
}

.home-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
}
</style>

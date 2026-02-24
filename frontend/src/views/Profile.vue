<template>
  <div class="profile page">
    <van-nav-bar title="个人中心" fixed />

    <div class="profile-header">
      <div class="avatar">
        {{ userStore.userInfo?.nickname?.[0] || 'U' }}
      </div>
      <div class="user-info">
        <h2 class="nickname">{{ userStore.userInfo?.nickname || '用户' }}</h2>
        <p class="username">@{{ userStore.userInfo?.username }}</p>
      </div>
      <van-button size="small" type="primary" @click="goToEdit">编辑</van-button>
    </div>

    <div class="menu-list">
      <van-cell-group>
        <van-cell title="我的收藏" is-link icon="star-o" @click="goToFavorites" />
        <van-cell title="我的文书" is-link icon="orders-o" @click="goToMyDocuments" />
        <van-cell title="我的案件" is-link icon="todo-list-o" @click="goToMyCases" />
        <van-cell title="合规记录" is-link icon="shield-o" @click="goToComplianceRecords" />
      </van-cell-group>
    </div>

    <div class="menu-list">
      <van-cell-group>
        <van-cell title="设置" is-link icon="setting-o" @click="goToSettings" />
        <van-cell title="关于我们" is-link icon="info-o" @click="goToAbout" />
        <van-cell title="帮助与反馈" is-link icon="question-o" @click="goToHelp" />
      </van-cell-group>
    </div>

    <div class="logout-section">
      <van-button block round type="danger" @click="handleLogout">
        退出登录
      </van-button>
    </div>

    <van-tabbar v-model="activeTab" @change="handleTabChange">
      <van-tabbar-item icon="home-o" to="/">首页</van-tabbar-item>
      <van-tabbar-item icon="chat-o" to="/chat">对话</van-tabbar-item>
      <van-tabbar-item icon="service-o" to="/consultation">咨询</van-tabbar-item>
      <van-tabbar-item icon="user-o" to="/profile">我的</van-tabbar-item>
    </van-tabbar>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { showConfirmDialog, showToast } from 'vant'
import { useUserStore } from '@/store/user'

const router = useRouter()
const userStore = useUserStore()
const activeTab = ref(3)

onMounted(async () => {
  try {
    await userStore.fetchUserInfo()
  } catch (error) {
    console.error('获取用户信息失败', error)
  }
})

function handleLogout() {
  showConfirmDialog({
    title: '确认退出',
    message: '确定要退出登录吗？'
  }).then(() => {
    userStore.logout()
    showToast({
      type: 'success',
      message: '已退出登录'
    })
    router.push('/login')
  }).catch(() => {})
}

function goToEdit() {
  showToast('编辑功能开发中')
}

function goToFavorites() {
  router.push('/tools?tab=favorites')
}

function goToMyDocuments() {
  router.push('/document?tab=my')
}

function goToMyCases() {
  router.push('/case?tab=my')
}

function goToComplianceRecords() {
  router.push('/compliance?tab=records')
}

function goToSettings() {
  showToast('设置功能开发中')
}

function goToAbout() {
  showToast('AI法律助手 v1.0.0')
}

function goToHelp() {
  showToast('帮助功能开发中')
}

function handleTabChange(index) {
  const paths = ['/', '/chat', '/consultation', '/profile']
  router.push(paths[index])
}
</script>

<style scoped>
.profile {
  padding-top: 46px;
  padding-bottom: 60px;
  background: #f5f5f5;
}

.profile-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 30px 20px;
  display: flex;
  align-items: center;
  color: white;
}

.avatar {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  font-weight: bold;
  margin-right: 16px;
}

.user-info {
  flex: 1;
}

.nickname {
  font-size: 20px;
  margin-bottom: 4px;
}

.username {
  font-size: 14px;
  opacity: 0.8;
}

.menu-list {
  margin: 16px;
}

.menu-list .van-cell-group {
  border-radius: 12px;
  overflow: hidden;
}

.logout-section {
  padding: 0 16px 20px;
}

.logout-section .van-button {
  background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);
  border: none;
  height: 48px;
  font-size: 16px;
}
</style>

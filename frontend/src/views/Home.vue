<template>
  <div class="home page">
    <div class="header">
      <h1 class="title">AI法律助手</h1>
    </div>

    <div class="quick-actions">
      <div class="action-item" @click="goToChat">
        <div class="action-icon chat">💬</div>
        <div class="action-label">AI对话</div>
      </div>
      <div class="action-item" @click="goToKnowledge">
        <div class="action-icon knowledge">📚</div>
        <div class="action-label">法律知识</div>
      </div>
      <div class="action-item" @click="goToConsultation">
        <div class="action-icon consultation">💡</div>
        <div class="action-label">法律咨询</div>
      </div>
      <div class="action-item" @click="goToDocument">
        <div class="action-icon document">📝</div>
        <div class="action-label">法律文书</div>
      </div>
      <div class="action-item" @click="goToCompliance">
        <div class="action-icon compliance">✅</div>
        <div class="action-label">合规审核</div>
      </div>
      <div class="action-item" @click="goToTools">
        <div class="action-icon tools">🔧</div>
        <div class="action-label">辅助工具</div>
      </div>
    </div>

    <div class="section">
      <h2 class="section-title">热门场景</h2>
      <div class="scene-tags">
        <van-tag plain type="primary" @click="quickAction('劳动纠纷')">劳动纠纷</van-tag>
        <van-tag plain type="primary" @click="quickAction('婚姻家庭')">婚姻家庭</van-tag>
        <van-tag plain type="primary" @click="quickAction('民间借贷')">民间借贷</van-tag>
        <van-tag plain type="primary" @click="quickAction('交通事故')">交通事故</van-tag>
        <van-tag plain type="primary" @click="quickAction('消费维权')">消费维权</van-tag>
        <van-tag plain type="primary" @click="quickAction('知识产权')">知识产权</van-tag>
      </div>
    </div>

    <div class="footer">
      <p class="tip">本服务仅供参考，不构成正式法律意见</p>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store/user'

const router = useRouter()
const userStore = useUserStore()

function goToChat() {
  router.push('/chat')
}

function goToKnowledge() {
  router.push('/knowledge')
}

function goToConsultation() {
  router.push('/consultation')
}

function goToDocument() {
  router.push('/document')
}

function goToCompliance() {
  router.push('/compliance')
}

function goToTools() {
  router.push('/tools')
}

function quickAction(type) {
  router.push({ path: '/chat', query: { type } })
}
</script>

<style scoped>
.home {
  background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
}

.header {
  padding: 40px 20px 30px;
  text-align: center;
  color: white;
}

.title {
  font-size: 28px;
  font-weight: bold;
  margin-bottom: 8px;
}

.subtitle {
  font-size: 14px;
  opacity: 0.9;
}

.quick-actions {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  padding: 24px 20px;
  background: white;
  border-radius: 20px 20px 0 0;
  margin-top: -10px;
}

.action-item {
  text-align: center;
  cursor: pointer;
}

.action-icon {
  width: 52px;
  height: 52px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 26px;
  margin: 0 auto 8px;
}

.action-icon.chat {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.action-icon.knowledge {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}

.action-icon.consultation {
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
}

.action-icon.document {
  background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
}

.action-icon.compliance {
  background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
}

.action-icon.tools {
  background: linear-gradient(135deg, #30cfd0 0%, #330867 100%);
}

.action-label {
  font-size: 13px;
  color: #333;
  font-weight: 500;
}

.section {
  padding: 20px;
  background: white;
}

.section-title {
  font-size: 18px;
  font-weight: bold;
  margin-bottom: 16px;
  color: #333;
}

.scene-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
}

.footer {
  padding: 20px;
  text-align: center;
  background: white;
  margin-top: 10px;
}

.tip {
  font-size: 12px;
  color: #999;
}
</style>

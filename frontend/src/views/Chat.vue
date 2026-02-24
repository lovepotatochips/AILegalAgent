<template>
  <div class="chat page">
    <van-nav-bar
      title="AI对话"
      left-arrow
      @click-left="goBack"
      fixed
    />

    <div class="chat-content">
      <div class="message-list" ref="messageListRef">
        <div
          v-for="message in chatStore.messages"
          :key="message.id"
          :class="['message-item', message.message_type === 'user' ? 'user' : 'assistant']"
        >
          <div class="message-avatar">
            {{ message.message_type === 'user' ? '👤' : '🤖' }}
          </div>
          <div class="message-bubble">
            <div class="message-text" v-html="formatMessage(message.content)"></div>
            <div class="message-time">{{ formatTime(message.created_at) }}</div>
          </div>
        </div>
        
        <div v-if="chatStore.loading" class="message-item assistant">
          <div class="message-avatar">🤖</div>
          <div class="message-bubble">
            <van-loading type="spinner" size="20" />
            <span class="loading-text">正在思考...</span>
          </div>
        </div>
      </div>
    </div>

    <div class="chat-input">
      <van-field
        v-model="inputMessage"
        type="textarea"
        placeholder="请输入您的问题..."
        autosize
        :rows="1"
        :maxlength="500"
        show-word-limit
        @keydown.enter.exact.prevent="handleSend"
      />
      <van-button
        type="primary"
        round
        icon="send"
        :loading="chatStore.loading"
        :disabled="!inputMessage.trim()"
        @click="handleSend"
      >
        发送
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
import { ref, nextTick, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useChatStore } from '@/store/chat'
import { showToast } from 'vant'

const router = useRouter()
const route = useRoute()
const chatStore = useChatStore()

const inputMessage = ref('')
const activeTab = ref(1)
const messageListRef = ref(null)

onMounted(async () => {
  if (route.query.type) {
    inputMessage.value = `关于${route.query.type}，我想咨询...`
  }
  
  await chatStore.fetchConversations()
  
  if (chatStore.conversations.length > 0) {
    const lastConversation = chatStore.conversations[0]
    await chatStore.fetchMessages(lastConversation.id)
  }
  
  scrollToBottom()
})

async function handleSend() {
  if (!inputMessage.value.trim()) return
  
  const message = inputMessage.value
  inputMessage.value = ''
  
  chatStore.addUserMessage(message)
  scrollToBottom()
  
  try {
    await chatStore.sendMessage(message, chatStore.currentConversationId)
    scrollToBottom()
  } catch (error) {
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '发送失败'
    })
  }
}

function scrollToBottom() {
  nextTick(() => {
    if (messageListRef.value) {
      messageListRef.value.scrollTop = messageListRef.value.scrollHeight
    }
  })
}

function formatMessage(content) {
  return content.replace(/\n/g, '<br>')
}

function formatTime(time) {
  const date = new Date(time)
  const now = new Date()
  const diff = now - date
  
  if (diff < 60000) return '刚刚'
  if (diff < 3600000) return `${Math.floor(diff / 60000)}分钟前`
  if (diff < 86400000) return `${Math.floor(diff / 3600000)}小时前`
  return date.toLocaleDateString()
}

function goBack() {
  router.push('/')
}

function handleTabChange(index) {
  const paths = ['/', '/chat', '/consultation', '/profile']
  router.push(paths[index])
}
</script>

<style scoped>
.chat {
  padding-top: 46px;
  padding-bottom: 100px;
  background: #f5f5f5;
}

.chat-content {
  flex: 1;
  overflow-y: auto;
  padding: 16px;
}

.message-list {
  min-height: calc(100vh - 200px);
}

.message-item {
  display: flex;
  margin-bottom: 16px;
  align-items: flex-start;
}

.message-item.user {
  flex-direction: row-reverse;
}

.message-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  flex-shrink: 0;
  background: white;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.message-item.user .message-avatar {
  margin-left: 12px;
}

.message-item.assistant .message-avatar {
  margin-right: 12px;
}

.message-bubble {
  max-width: 70%;
  background: white;
  border-radius: 12px;
  padding: 12px 16px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.message-item.user .message-bubble {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.message-text {
  font-size: 14px;
  line-height: 1.6;
  word-break: break-word;
}

.message-time {
  font-size: 12px;
  color: #999;
  margin-top: 4px;
  text-align: right;
}

.message-item.user .message-time {
  color: rgba(255, 255, 255, 0.8);
}

.loading-text {
  margin-left: 8px;
  font-size: 14px;
}

.chat-input {
  position: fixed;
  bottom: 50px;
  left: 0;
  right: 0;
  background: white;
  padding: 12px 16px;
  display: flex;
  align-items: flex-end;
  gap: 12px;
  border-top: 1px solid #eee;
}

.chat-input .van-field {
  flex: 1;
  background: #f5f5f5;
  border-radius: 20px;
}
</style>

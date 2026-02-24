<template>
  <div class="consultation-result page">
    <van-nav-bar
      title="咨询结果"
      left-arrow
      @click-left="goBack"
      fixed
    />

    <div class="content" v-if="result">
      <van-cell-group inset title="咨询问题">
        <van-cell :title="result.question" :label="result.created_at" />
      </van-cell-group>

      <van-cell-group inset title="咨询回答">
        <div class="answer-content">
          {{ result.answer }}
        </div>
      </van-cell-group>

      <van-cell-group inset title="法律依据" v-if="result.legal_basis">
        <van-cell :value="result.legal_basis" />
      </van-cell-group>

      <van-cell-group inset title="解决方案" v-if="result.solution">
        <van-cell :value="result.solution" />
      </van-cell-group>

      <van-cell-group inset title="风险提示" v-if="result.risk_warning">
        <van-cell :value="result.risk_warning" />
      </van-cell-group>

      <van-cell-group inset title="所需材料" v-if="result.materials_needed && result.materials_needed.length > 0">
        <van-cell>
          <template #title>
            <van-tag v-for="item in result.materials_needed" :key="item" type="primary" size="medium" class="tag-item">
              {{ item }}
            </van-tag>
          </template>
        </van-cell>
      </van-cell-group>

      <van-cell-group inset title="操作步骤" v-if="result.steps && result.steps.length > 0">
        <van-steps direction="vertical" :active="result.steps.length - 1">
          <van-step v-for="(step, index) in result.steps" :key="index">
            {{ step }}
          </van-step>
        </van-steps>
      </van-cell-group>

      <div class="action-section">
        <van-button
          round
          block
          type="primary"
          @click="goBack"
          class="back-btn"
        >
          返回咨询
        </van-button>
        <van-button
          round
          block
          type="default"
          @click="newConsultation"
          class="new-btn"
        >
          新建咨询
        </van-button>
      </div>
    </div>

    <div class="tips">
      <van-notice-bar
        left-icon="info-o"
        text="本咨询建议仅供参考，不构成正式法律意见。复杂案件建议委托专业律师。"
      />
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
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()

const activeTab = ref(2)
const result = ref(null)

onMounted(() => {
  if (route.query.result) {
    try {
      result.value = JSON.parse(route.query.result)
    } catch (error) {
      console.error('解析结果失败:', error)
    }
  }
})

function goBack() {
  router.back()
}

function newConsultation() {
  router.push('/consultation')
}

function handleTabChange(index) {
  const paths = ['/', '/chat', '/consultation', '/profile']
  router.push(paths[index])
}
</script>

<style scoped>
.consultation-result {
  padding-top: 46px;
  padding-bottom: 60px;
  background: #f5f5f5;
  min-height: 100vh;
}

.content {
  padding: 16px;
}

.answer-content {
  padding: 16px;
  line-height: 1.8;
  white-space: pre-wrap;
  color: #333;
  font-size: 15px;
}

.action-section {
  margin-top: 20px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.back-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  height: 44px;
  font-size: 16px;
  font-weight: 500;
}

.new-btn {
  height: 44px;
  font-size: 16px;
}

.tag-item {
  margin-right: 8px;
  margin-bottom: 8px;
}

.tips {
  padding: 0 16px 16px;
}
</style>

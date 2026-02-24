<template>
  <div class="consultation page">
    <van-nav-bar
      title="法律咨询"
      left-arrow
      @click-left="goBack"
      fixed
    />

    <div class="content">
      <van-form @submit="handleConsult">
        <van-cell-group inset title="咨询信息">
          <van-field
            v-model="form.question"
            type="textarea"
            label="咨询问题"
            placeholder="请详细描述您遇到的法律问题..."
            :rows="5"
            :maxlength="1000"
            show-word-limit
            :rules="[{ required: true, message: '请输入咨询问题' }]"
          />
          <van-field
            v-model="form.category"
            name="category"
            label="问题类别"
            placeholder="选择问题类别"
            readonly
            is-link
            @click="showCategoryPicker = true"
            :rules="[{ required: true, message: '请选择问题类别' }]"
          />
          <van-field
            v-model="form.context"
            type="textarea"
            label="补充信息"
            placeholder="请提供更多背景信息（可选）"
            :rows="3"
            :maxlength="500"
            show-word-limit
          />
        </van-cell-group>

        <van-cell-group inset title="咨询类型">
          <van-radio-group v-model="form.is_deep" direction="horizontal">
            <van-radio :name="false">快速咨询</van-radio>
            <van-radio :name="true">深度咨询</van-radio>
          </van-radio-group>
        </van-cell-group>

        <div class="submit-section">
          <van-button
            round
            block
            type="primary"
            native-type="submit"
            :loading="loading"
            loading-text="咨询中..."
            class="submit-btn"
          >
            提交咨询
          </van-button>
        </div>
      </van-form>

      <van-popup v-model:show="showCategoryPicker" position="bottom">
        <van-picker
          :columns="categoryOptions"
          @confirm="onConfirmCategory"
          @cancel="showCategoryPicker = false"
        />
      </van-popup>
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
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { showToast, showSuccessToast } from 'vant'
import { consult } from '@/api/consultation'

const router = useRouter()

const loading = ref(false)
const showCategoryPicker = ref(false)
const activeTab = ref(2)
const form = ref({
  question: '',
  category: '',
  context: '',
  is_deep: false
})

const categoryOptions = [
  { text: '婚姻家庭', value: 'marriage' },
  { text: '劳动纠纷', value: 'labor' },
  { text: '民间借贷', value: 'debt' },
  { text: '交通事故', value: 'accident' },
  { text: '消费维权', value: 'consumer' },
  { text: '知识产权', value: 'ip' },
  { text: '房产纠纷', value: 'property' },
  { text: '刑事相关', value: 'criminal' },
  { text: '其他问题', value: 'other' }
]

function onConfirmCategory({ selectedOptions }) {
  form.value.category = selectedOptions[0].value
  showCategoryPicker.value = false
}

async function handleConsult() {
  loading.value = true
  try {
    const result = await consult(form.value)
    
    showSuccessToast('咨询成功')
    
    router.push({
      path: '/consultation-result',
      query: { result: JSON.stringify(result) }
    })
  } catch (error) {
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '咨询失败'
    })
  } finally {
    loading.value = false
  }
}

function goBack() {
  router.back()
}

function handleTabChange(index) {
  const paths = ['/', '/chat', '/consultation', '/profile']
  router.push(paths[index])
}
</script>

<style scoped>
.consultation {
  padding-top: 46px;
  padding-bottom: 60px;
  background: #f5f5f5;
}

.content {
  padding: 16px;
}

.submit-section {
  margin-top: 20px;
}

.submit-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  height: 48px;
  font-size: 16px;
  font-weight: 500;
}

.tips {
  padding: 0 16px 16px;
}
</style>

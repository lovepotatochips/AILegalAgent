<template>
  <div class="document-detail page">
    <van-nav-bar
      title="文书详情"
      left-arrow
      @click-left="goBack"
      fixed
    >
      <template #right>
        <van-icon name="ellipsis" @click="showActionSheet = true" />
      </template>
    </van-nav-bar>

    <div class="content" v-if="document">
      <van-cell-group inset title="基本信息">
        <van-cell title="文书标题" :value="document.title" />
        <van-cell title="文书类型" :value="document.document_type" />
        <van-cell title="状态">
          <template #value>
            <van-tag :type="getStatusType(document.status)">
              {{ getStatusText(document.status) }}
            </van-tag>
          </template>
        </van-cell>
        <van-cell title="创建时间" :value="formatDate(document.created_at)" />
      </van-cell-group>

      <van-cell-group inset title="文书内容">
        <div class="document-content">
          {{ document.content }}
        </div>
      </van-cell-group>

      <van-cell-group inset title="优化建议" v-if="document.optimization_suggestions">
        <div class="suggestions">
          <div v-for="(suggestion, index) in suggestions" :key="index" class="suggestion-item">
            <van-tag :type="getSuggestionType(suggestion.level)" size="small">
              {{ getSuggestionTypeText(suggestion.level) }}
            </van-tag>
            <span>{{ suggestion.message }}</span>
          </div>
        </div>
      </van-cell-group>

      <div class="action-section">
        <van-button
          round
          block
          type="primary"
          @click="handleOptimize"
          :loading="loading"
          loading-text="优化中..."
          class="optimize-btn"
        >
          智能优化
        </van-button>
        <van-button
          round
          block
          type="default"
          @click="handleDownload"
          class="download-btn"
        >
          下载文档
        </van-button>
      </div>
    </div>

    <van-action-sheet
      v-model:show="showActionSheet"
      :actions="actions"
      cancel-text="取消"
      close-on-click-action
      @select="onSelectAction"
    />

    <van-dialog
      v-model:show="showDeleteDialog"
      title="确认删除"
      show-cancel-button
      @confirm="handleDelete"
    >
      <p style="text-align: center; padding: 20px;">确定要删除此文书吗？</p>
    </van-dialog>

    <van-tabbar v-model="activeTab" @change="handleTabChange">
      <van-tabbar-item icon="home-o" to="/">首页</van-tabbar-item>
      <van-tabbar-item icon="chat-o" to="/chat">对话</van-tabbar-item>
      <van-tabbar-item icon="description-o" to="/document">文书</van-tabbar-item>
      <van-tabbar-item icon="user-o" to="/profile">我的</van-tabbar-item>
    </van-tabbar>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { showToast, showSuccessToast, showConfirmDialog } from 'vant'
import { getDocumentDetail, optimizeDocument, deleteDocument } from '@/api/document'

const router = useRouter()
const route = useRoute()

const activeTab = ref(2)
const document = ref(null)
const loading = ref(false)
const showActionSheet = ref(false)
const showDeleteDialog = ref(false)

const suggestions = computed(() => {
  if (!document.value || !document.value.optimization_suggestions) return []
  try {
    return JSON.parse(document.value.optimization_suggestions)
  } catch {
    return []
  }
})

const actions = [
  { name: '编辑文档', value: 'edit' },
  { name: '分享文档', value: 'share' },
  { name: '删除文档', value: 'delete' }
]

onMounted(() => {
  loadDocumentDetail()
})

async function loadDocumentDetail() {
  const documentId = route.params.id
  if (!documentId) {
    showToast('文档ID不存在')
    router.back()
    return
  }

  try {
    document.value = await getDocumentDetail(documentId)
  } catch (error) {
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '加载失败'
    })
  }
}

async function handleOptimize() {
  loading.value = true
  try {
    const result = await optimizeDocument({
      document_id: document.value.id,
      original_content: document.value.content
    })
    
    document.value.content = result.optimized_content
    document.value.optimization_suggestions = JSON.stringify(result.suggestions)
    document.value.status = 'optimized'
    
    showSuccessToast('优化成功')
  } catch (error) {
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '优化失败'
    })
  } finally {
    loading.value = false
  }
}

function handleDownload() {
  const content = document.value.content
  const blob = new Blob([content], { type: 'text/plain;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = `${document.value.title}.txt`
  link.click()
  URL.revokeObjectURL(url)
  
  showSuccessToast('下载成功')
}

async function handleDelete() {
  try {
    await deleteDocument(document.value.id)
    showSuccessToast('删除成功')
    router.back()
  } catch (error) {
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '删除失败'
    })
  }
}

function onSelectAction(action) {
  switch (action.value) {
    case 'edit':
      showToast('编辑功能开发中')
      break
    case 'share':
      showToast('分享功能开发中')
      break
    case 'delete':
      showDeleteDialog.value = true
      break
  }
}

function getStatusType(status) {
  const types = {
    draft: 'default',
    generated: 'success',
    optimized: 'warning',
    completed: 'primary'
  }
  return types[status] || 'default'
}

function getStatusText(status) {
  const texts = {
    draft: '草稿',
    generated: '已生成',
    optimized: '已优化',
    completed: '已完成'
  }
  return texts[status] || status
}

function getSuggestionType(level) {
  const types = {
    high: 'danger',
    medium: 'warning',
    low: 'primary'
  }
  return types[level] || 'default'
}

function getSuggestionTypeText(level) {
  const texts = {
    high: '重要',
    medium: '建议',
    low: '提示'
  }
  return texts[level] || level
}

function formatDate(dateString) {
  const date = new Date(dateString)
  return date.toLocaleString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

function goBack() {
  router.back()
}

function handleTabChange(index) {
  const paths = ['/', '/chat', '/document', '/profile']
  router.push(paths[index])
}
</script>

<style scoped>
.document-detail {
  padding-top: 46px;
  padding-bottom: 60px;
  background: #f5f5f5;
  min-height: 100vh;
}

.content {
  padding: 12px;
}

.document-content {
  padding: 16px;
  line-height: 2;
  white-space: pre-wrap;
  color: #333;
  font-size: 15px;
  background: white;
  border-radius: 8px;
}

.suggestions {
  padding: 16px;
}

.suggestion-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 0;
  border-bottom: 1px solid #eee;
}

.suggestion-item:last-child {
  border-bottom: none;
}

.action-section {
  margin-top: 20px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.optimize-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  height: 48px;
  font-size: 16px;
  font-weight: 500;
}

.download-btn {
  height: 48px;
  font-size: 16px;
}
</style>

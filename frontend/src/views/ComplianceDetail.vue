<template>
  <div class="compliance-detail page">
    <van-nav-bar
      title="审核详情"
      left-arrow
      @click-left="goBack"
      fixed
    >
      <template #right>
        <van-icon name="delete-o" @click="showDeleteDialog = true" />
      </template>
    </van-nav-bar>

    <div class="content" v-if="checkDetail">
      <van-cell-group inset title="审核信息">
        <van-cell title="审核类型">
          <template #value>
            <van-tag type="primary">{{ getCheckTypeText(checkDetail.check_type) }}</van-tag>
          </template>
        </van-cell>
        <van-cell title="目标名称" :value="checkDetail.target_name || '-'" />
        <van-cell title="创建时间" :value="formatDate(checkDetail.created_at)" />
      </van-cell-group>

      <van-cell-group inset title="风险统计">
        <div class="risk-stats">
          <div class="stat-item high">
            <div class="stat-value">{{ checkDetail.high_risk_count }}</div>
            <div class="stat-label">高风险</div>
          </div>
          <div class="stat-item medium">
            <div class="stat-value">{{ checkDetail.medium_risk_count }}</div>
            <div class="stat-label">中风险</div>
          </div>
          <div class="stat-item low">
            <div class="stat-value">{{ checkDetail.low_risk_count }}</div>
            <div class="stat-label">低风险</div>
          </div>
        </div>
      </van-cell-group>

      <van-cell-group inset title="审核内容">
        <div class="check-content">
          {{ checkDetail.content }}
        </div>
      </van-cell-group>

      <van-cell-group inset title="风险详情">
        <div v-if="reports.length === 0" class="empty-reports">
          <van-empty description="未发现风险" />
        </div>
        <div v-else class="reports-list">
          <div
            v-for="report in reports"
            :key="report.id"
            class="report-item"
            :class="report.risk_level"
          >
            <div class="report-header">
              <van-tag :type="getRiskType(report.risk_level)" size="small">
                {{ getRiskLevelText(report.risk_level) }}
              </van-tag>
              <span class="report-location">{{ report.risk_location || '全文' }}</span>
            </div>
            <div class="report-description">{{ report.risk_description }}</div>
            <div class="report-suggestion" v-if="report.suggestion">
              <van-icon name="info-o" />
              <span>{{ report.suggestion }}</span>
            </div>
            <div class="report-law" v-if="report.applicable_law">
              <van-icon name="description" />
              <span>{{ report.applicable_law }}</span>
            </div>
          </div>
        </div>
      </van-cell-group>
    </div>

    <van-dialog
      v-model:show="showDeleteDialog"
      title="确认删除"
      show-cancel-button
      @confirm="handleDelete"
    >
      <p style="text-align: center; padding: 20px;">确定要删除此审核记录吗？</p>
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
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { showToast, showSuccessToast } from 'vant'
import { getComplianceCheckDetail, getComplianceReports, deleteComplianceCheck } from '@/api/compliance'

const router = useRouter()
const route = useRoute()

const activeTab = ref(0)
const checkDetail = ref(null)
const reports = ref([])
const loading = ref(false)
const showDeleteDialog = ref(false)

onMounted(() => {
  loadCheckDetail()
  loadReports()
})

async function loadCheckDetail() {
  const checkId = route.params.id
  if (!checkId) {
    showToast('审核ID不存在')
    router.back()
    return
  }

  try {
    checkDetail.value = await getComplianceCheckDetail(checkId)
  } catch (error) {
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '加载失败'
    })
  }
}

async function loadReports() {
  const checkId = route.params.id
  try {
    reports.value = await getComplianceReports(checkId)
  } catch (error) {
    showToast({
      type: 'fail',
      message: '加载报告失败'
    })
  }
}

async function handleDelete() {
  try {
    await deleteComplianceCheck(checkDetail.value.id)
    showSuccessToast('删除成功')
    router.back()
  } catch (error) {
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '删除失败'
    })
  }
}

function getRiskType(level) {
  const types = {
    high: 'danger',
    medium: 'warning',
    low: 'success'
  }
  return types[level] || 'default'
}

function getRiskLevelText(level) {
  const texts = {
    high: '高风险',
    medium: '中风险',
    low: '低风险'
  }
  return texts[level] || level
}

function getCheckTypeText(type) {
  const types = {
    contract: '合同审核',
    policy: '制度审核',
    workplace: '职场合规',
    behavior: '行为合规'
  }
  return types[type] || type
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
.compliance-detail {
  padding-top: 46px;
  padding-bottom: 60px;
  background: #f5f5f5;
  min-height: 100vh;
}

.content {
  padding: 12px;
}

.risk-stats {
  display: flex;
  justify-content: space-around;
  padding: 20px 0;
  background: white;
  border-radius: 8px;
}

.stat-item {
  text-align: center;
  padding: 16px;
  border-radius: 12px;
  min-width: 80px;
}

.stat-item.high {
  background: linear-gradient(135deg, #ff6b6b 0%, #ee5a5a 100%);
  color: white;
}

.stat-item.medium {
  background: linear-gradient(135deg, #feca57 0%, #ff9f43 100%);
  color: white;
}

.stat-item.low {
  background: linear-gradient(135deg, #1dd1a1 0%, #10ac84 100%);
  color: white;
}

.stat-value {
  font-size: 28px;
  font-weight: bold;
  margin-bottom: 4px;
}

.stat-label {
  font-size: 13px;
  opacity: 0.9;
}

.check-content {
  padding: 16px;
  line-height: 1.8;
  white-space: pre-wrap;
  color: #333;
  font-size: 14px;
  background: white;
  border-radius: 8px;
}

.empty-reports {
  padding: 40px 0;
}

.reports-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  padding: 16px;
}

.report-item {
  background: white;
  border-radius: 12px;
  padding: 16px;
  border-left: 4px solid;
}

.report-item.high {
  border-left-color: #ee5a5a;
  background: linear-gradient(to right, #fff5f5, white);
}

.report-item.medium {
  border-left-color: #ff9f43;
  background: linear-gradient(to right, #fff9f0, white);
}

.report-item.low {
  border-left-color: #10ac84;
  background: linear-gradient(to right, #f0fdfa, white);
}

.report-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.report-location {
  font-size: 12px;
  color: #999;
}

.report-description {
  font-size: 15px;
  color: #333;
  line-height: 1.6;
  margin-bottom: 12px;
  font-weight: 500;
}

.report-suggestion {
  display: flex;
  align-items: flex-start;
  gap: 6px;
  font-size: 14px;
  color: #667eea;
  margin-bottom: 8px;
  line-height: 1.6;
}

.report-suggestion .van-icon {
  margin-top: 2px;
  flex-shrink: 0;
}

.report-law {
  display: flex;
  align-items: flex-start;
  gap: 6px;
  font-size: 13px;
  color: #666;
  line-height: 1.6;
  padding-top: 8px;
  border-top: 1px solid #eee;
}

.report-law .van-icon {
  margin-top: 2px;
  flex-shrink: 0;
}
</style>

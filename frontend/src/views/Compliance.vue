<template>
  <div class="compliance page">
    <van-nav-bar
      title="合规审核"
      left-arrow
      @click-left="goBack"
      fixed
    />

    <van-tabs v-model:active="activeTab" sticky>
      <van-tab title="合同审核" name="contract">
        <div class="content">
          <div class="upload-section">
            <van-uploader
              v-model="fileList"
              :after-read="afterRead"
              :max-count="1"
              accept=".txt,.doc,.docx,.pdf"
            >
              <div class="upload-box">
                <van-icon name="plus" size="40" color="#999" />
                <p>点击上传合同文件</p>
                <p class="upload-tip">支持 .txt, .doc, .docx, .pdf</p>
              </div>
            </van-uploader>
          </div>

          <van-cell-group inset title="或输入合同内容">
            <van-field
              v-model="contractContent"
              type="textarea"
              placeholder="请粘贴合同内容..."
              :rows="8"
              :maxlength="5000"
              show-word-limit
            />
          </van-cell-group>

          <div class="submit-section">
            <van-button
              round
              block
              type="primary"
              :loading="loading"
              loading-text="审核中..."
              @click="handleCheck"
            >
              开始审核
            </van-button>
          </div>
        </div>
      </van-tab>

      <van-tab title="制度审核" name="policy">
        <div class="content">
          <van-cell-group inset title="制度信息">
            <van-field
              v-model="policyForm.target_name"
              label="制度名称"
              placeholder="请输入制度名称"
            />
            <van-field
              v-model="policyForm.content"
              type="textarea"
              label="制度内容"
              placeholder="请输入制度内容..."
              :rows="8"
              :maxlength="5000"
              show-word-limit
            />
          </van-cell-group>

          <div class="submit-section">
            <van-button
              round
              block
              type="primary"
              :loading="loading"
              loading-text="审核中..."
              @click="handlePolicyCheck"
            >
              开始审核
            </van-button>
          </div>
        </div>
      </van-tab>

      <van-tab title="审核记录" name="records">
        <div class="content">
          <van-pull-refresh v-model="refreshing" @refresh="onRefresh">
            <van-list
              v-model:loading="loading"
              :finished="finished"
              finished-text="没有更多了"
              @load="onLoad"
            >
              <div
                v-for="check in checkRecords"
                :key="check.id"
                class="check-item"
                @click="viewCheckDetail(check)"
              >
                <div class="check-header">
                  <h3 class="check-title">{{ check.target_name || '合规检查' }}</h3>
                  <van-tag :type="getRiskType(check)" size="small">{{ getRiskText(check) }}</van-tag>
                </div>
                <p class="check-type">{{ getCheckTypeText(check.check_type) }}</p>
                <p class="check-date">{{ formatDate(check.created_at) }}</p>
                <div class="check-stats">
                  <span>高风险: {{ check.high_risk_count }}</span>
                  <span>中风险: {{ check.medium_risk_count }}</span>
                  <span>低风险: {{ check.low_risk_count }}</span>
                </div>
              </div>
            </van-list>
          </van-pull-refresh>
        </div>
      </van-tab>
    </van-tabs>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { showToast } from 'vant'
import { uploadCheck, checkCompliance, getComplianceChecks } from '@/api/compliance'

const router = useRouter()

const activeTab = ref('contract')
const fileList = ref([])
const contractContent = ref('')
const loading = ref(false)
const refreshing = ref(false)
const finished = ref(false)
const checkRecords = ref([])
const page = ref(0)

const policyForm = ref({
  target_name: '',
  content: ''
})

async function afterRead(file) {
  loading.value = true
  try {
    const result = await uploadCheck(file.file, 'contract')
    showToast({
      type: 'success',
      message: '上传成功，正在审核...'
    })
    activeTab.value = 'records'
    onRefresh()
  } catch (error) {
    showToast({
      type: 'fail',
      message: '审核失败'
    })
  } finally {
    loading.value = false
  }
}

async function handleCheck() {
  if (!contractContent.value && fileList.value.length === 0) {
    showToast('请上传文件或输入内容')
    return
  }

  loading.value = true
  try {
    await checkCompliance({
      check_type: 'contract',
      target_type: 'contract',
      content: contractContent.value
    })
    showToast({
      type: 'success',
      message: '审核成功'
    })
    activeTab.value = 'records'
    onRefresh()
    contractContent.value = ''
    fileList.value = []
  } catch (error) {
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '审核失败'
    })
  } finally {
    loading.value = false
  }
}

async function handlePolicyCheck() {
  if (!policyForm.value.content) {
    showToast('请输入制度内容')
    return
  }

  loading.value = true
  try {
    await checkCompliance({
      check_type: 'policy',
      target_type: 'policy',
      target_name: policyForm.value.target_name,
      content: policyForm.value.content
    })
    showToast({
      type: 'success',
      message: '审核成功'
    })
    activeTab.value = 'records'
    onRefresh()
    policyForm.value = { target_name: '', content: '' }
  } catch (error) {
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '审核失败'
    })
  } finally {
    loading.value = false
  }
}

async function loadCheckRecords() {
  if (finished.value) return

  loading.value = true
  try {
    const data = await getComplianceChecks({ skip: page.value * 20, limit: 20 })
    if (page.value === 0) checkRecords.value = data
    else checkRecords.value.push(...data)
    if (data.length < 20) finished.value = true
    page.value++
  } catch (error) {
    showToast({
      type: 'fail',
      message: '加载失败'
    })
  } finally {
    loading.value = false
    refreshing.value = false
  }
}

function onLoad() {
  loadCheckRecords()
}

function onRefresh() {
  finished.value = false
  page.value = 0
  loadCheckRecords()
}

function viewCheckDetail(check) {
  router.push(`/compliance/${check.id}`)
}

function getRiskType(check) {
  if (check.high_risk_count > 0) return 'danger'
  if (check.medium_risk_count > 0) return 'warning'
  return 'success'
}

function getRiskText(check) {
  if (check.high_risk_count > 0) return '高风险'
  if (check.medium_risk_count > 0) return '中风险'
  return '低风险'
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

function formatDate(date) {
  return new Date(date).toLocaleString()
}

function goBack() {
  router.back()
}
</script>

<style scoped>
.compliance {
  background: #f5f5f5;
  min-height: 100vh;
}

.content {
  padding: 16px;
}

.upload-section {
  background: white;
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 12px;
}

.upload-box {
  text-align: center;
  padding: 20px;
  border: 2px dashed #ddd;
  border-radius: 8px;
  cursor: pointer;
}

.upload-box p {
  margin: 8px 0;
  color: #333;
}

.upload-tip {
  font-size: 12px;
  color: #999;
}

.submit-section {
  margin-top: 20px;
}

.submit-section .van-button {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  height: 48px;
  font-size: 16px;
  font-weight: 500;
}

.check-item {
  background: white;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;
  cursor: pointer;
}

.check-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.check-title {
  font-size: 15px;
  font-weight: bold;
  color: #333;
}

.check-type {
  font-size: 13px;
  color: #667eea;
  margin-bottom: 4px;
}

.check-date {
  font-size: 12px;
  color: #999;
  margin-bottom: 8px;
}

.check-stats {
  display: flex;
  gap: 12px;
  font-size: 12px;
  color: #666;
}
</style>

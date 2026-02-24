<template>
  <div class="document page">
    <van-nav-bar
      title="法律文书"
      left-arrow
      @click-left="goBack"
      fixed
    />

    <van-tabs v-model:active="activeTab" sticky>
      <van-tab title="文书模板" name="templates">
        <div class="search-bar">
          <van-search
            v-model="searchKeyword"
            placeholder="搜索文书模板"
            @search="handleSearch"
          />
        </div>

        <div class="content">
          <div class="template-grid">
            <div
              v-for="template in templates"
              :key="template.id"
              class="template-item"
              @click="selectTemplate(template)"
            >
              <div class="template-icon">📄</div>
              <h3 class="template-name">{{ template.name }}</h3>
              <p class="template-desc">{{ template.description }}</p>
              <van-tag plain type="primary" size="small">{{ template.category }}</van-tag>
            </div>
          </div>
        </div>
      </van-tab>

      <van-tab title="生成文书" name="generate">
        <div class="content">
          <van-form @submit="handleGenerate">
            <van-cell-group inset title="文书信息">
              <van-field
                v-model="generateForm.document_type"
                name="document_type"
                label="文书类型"
                placeholder="选择文书类型"
                readonly
                is-link
                @click="showTypePicker = true"
                :rules="[{ required: true, message: '请选择文书类型' }]"
              />
              <van-field
                v-model="generateForm.title"
                name="title"
                label="文书标题"
                placeholder="请输入文书标题"
                :rules="[{ required: true, message: '请输入文书标题' }]"
              />
            </van-cell-group>

            <van-cell-group inset title="文书内容" v-if="showFields">
              <van-field
                v-for="field in currentFields"
                :key="field.key"
                v-model="generateForm.fields[field.key]"
                :name="field.key"
                :label="field.label"
                :placeholder="field.placeholder"
                :rules="field.required ? [{ required: true, message: `请输入${field.label}` }] : []"
              />
            </van-cell-group>

            <div class="submit-section">
              <van-button
                round
                block
                type="primary"
                native-type="submit"
                :loading="loading"
                loading-text="生成中..."
                class="submit-btn"
              >
                生成文书
              </van-button>
            </div>
          </van-form>

          <van-popup v-model:show="showTypePicker" position="bottom">
            <van-picker
              :columns="documentTypes"
              @confirm="onConfirmType"
              @cancel="showTypePicker = false"
            />
          </van-popup>
        </div>
      </van-tab>

      <van-tab title="我的文书" name="my-documents">
        <div class="content">
          <van-pull-refresh v-model="refreshing" @refresh="onRefresh">
            <van-list
              v-model:loading="loading"
              :finished="finished"
              finished-text="没有更多了"
              @load="onLoad"
            >
              <div
                v-for="doc in myDocuments"
                :key="doc.id"
                class="document-item"
              >
                <div class="doc-header">
                  <h3 class="doc-title">{{ doc.title }}</h3>
                  <van-tag :type="getStatusType(doc.status)" size="small">{{ getStatusText(doc.status) }}</van-tag>
                </div>
                <p class="doc-type">{{ doc.document_type }}</p>
                <p class="doc-preview">{{ doc.content.substring(0, 80) }}...</p>
                <div class="doc-actions">
                  <van-button size="small" type="primary" @click="viewDocument(doc)">查看</van-button>
                  <van-button size="small" @click="optimizeDocument(doc)">优化</van-button>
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
import { getDocumentTemplates, generateDocument, getMyDocuments } from '@/api/document'

const router = useRouter()

const activeTab = ref('templates')
const searchKeyword = ref('')
const loading = ref(false)
const refreshing = ref(false)
const finished = ref(false)
const showTypePicker = ref(false)
const templates = ref([])
const myDocuments = ref([])
const page = ref(0)
const showFields = ref(false)
const currentFields = ref([])

const generateForm = ref({
  document_type: '',
  title: '',
  fields: {}
})

const documentTypes = [
  { text: '借条', value: 'iou' },
  { text: '欠条', value: 'debt_note' },
  { text: '劳动合同', value: 'labor_contract' },
  { text: '合作协议', value: 'cooperation' },
  { text: '保密协议', value: 'nda' },
  { text: '离婚协议', value: 'divorce' },
  { text: '租赁合同', value: 'lease' },
  { text: '授权委托书', value: 'authorization' }
]

const fieldTemplates = {
  oiu: [
    { key: 'lender', label: '出借人', placeholder: '请输入出借人姓名', required: true },
    { key: 'borrower', label: '借款人', placeholder: '请输入借款人姓名', required: true },
    { key: 'amount', label: '借款金额', placeholder: '请输入借款金额', required: true },
    { key: 'amount_cn', label: '大写金额', placeholder: '请输入大写金额', required: true },
    { key: 'purpose', label: '借款用途', placeholder: '请输入借款用途', required: false },
    { key: 'start_date', label: '借款开始日期', placeholder: '请选择日期', required: true },
    { key: 'end_date', label: '借款结束日期', placeholder: '请选择日期', required: true },
    { key: 'interest_rate', label: '年利率', placeholder: '请输入年利率', required: false }
  ]
}

async function loadTemplates() {
  try {
    const data = await getDocumentTemplates()
    templates.value = data
  } catch (error) {
    showToast({
      type: 'fail',
      message: '加载模板失败'
    })
  }
}

async function loadMyDocuments() {
  if (finished.value) return

  loading.value = true
  try {
    const data = await getMyDocuments({ skip: page.value * 20, limit: 20 })
    if (page.value === 0) myDocuments.value = data
    else myDocuments.value.push(...data)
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
  loadMyDocuments()
}

function onRefresh() {
  finished.value = false
  page.value = 0
  loadMyDocuments()
}

function selectTemplate(template) {
  activeTab.value = 'generate'
  generateForm.value.document_type = template.name
  generateForm.value.title = template.name
  showFields.value = true
}

function onConfirmType({ selectedOptions }) {
  generateForm.value.document_type = selectedOptions[0].text
  showTypePicker.value = false
  showFields.value = true
  
  const typeKey = selectedOptions[0].value
  if (fieldTemplates[typeKey]) {
    currentFields.value = fieldTemplates[typeKey]
  } else {
    currentFields.value = [
      { key: 'content', label: '文书内容', placeholder: '请输入文书内容', required: true }
    ]
  }
}

async function handleGenerate() {
  loading.value = true
  try {
    const result = await generateDocument(generateForm.value)
    showToast({
      type: 'success',
      message: '生成成功'
    })
    activeTab.value = 'my-documents'
    onRefresh()
  } catch (error) {
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '生成失败'
    })
  } finally {
    loading.value = false
  }
}

function viewDocument(doc) {
  router.push(`/document/${doc.id}`)
}

function optimizeDocument(doc) {
  router.push(`/document/${doc.id}`)
}

function handleSearch() {
  loadTemplates()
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

function goBack() {
  router.back()
}

loadTemplates()
</script>

<style scoped>
.document {
  background: #f5f5f5;
  min-height: 100vh;
}

.search-bar {
  background: white;
  padding: 8px 16px;
}

.content {
  padding: 12px;
}

.template-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
}

.template-item {
  background: white;
  border-radius: 12px;
  padding: 16px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s;
}

.template-item:active {
  transform: scale(0.98);
}

.template-icon {
  font-size: 32px;
  margin-bottom: 12px;
}

.template-name {
  font-size: 14px;
  font-weight: bold;
  margin-bottom: 8px;
}

.template-desc {
  font-size: 12px;
  color: #999;
  margin-bottom: 12px;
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

.document-item {
  background: white;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;
}

.doc-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.doc-title {
  font-size: 15px;
  font-weight: bold;
  color: #333;
}

.doc-type {
  font-size: 13px;
  color: #667eea;
  margin-bottom: 8px;
}

.doc-preview {
  font-size: 13px;
  color: #666;
  line-height: 1.6;
  margin-bottom: 12px;
}

.doc-actions {
  display: flex;
  gap: 8px;
}

.doc-actions .van-button {
  flex: 1;
}
</style>

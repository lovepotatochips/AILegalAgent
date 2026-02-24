<template>
  <div class="knowledge page">
    <van-nav-bar
      title="法律知识"
      left-arrow
      @click-left="goBack"
      fixed
    />

    <van-tabs v-model:active="activeTab" sticky>
      <van-tab title="法条查询" name="laws">
        <div class="search-bar">
          <van-search
            v-model="searchKeyword"
            placeholder="搜索法条名称、关键词"
            @search="handleSearch"
          />
          <van-dropdown-menu>
            <van-dropdown-item v-model="lawType" :options="lawTypeOptions" @change="handleSearch" />
          </van-dropdown-menu>
        </div>

        <div class="content">
          <van-pull-refresh v-model="refreshing" @refresh="onRefresh">
            <van-list
              v-model:loading="loading"
              :finished="finished"
              finished-text="没有更多了"
              @load="onLoad"
            >
              <div
                v-for="law in laws"
                :key="law.id"
                class="law-item"
                @click="viewLawDetail(law)"
              >
                <div class="law-header">
                  <span class="law-name">{{ law.law_name }}</span>
                  <span class="law-article">{{ law.article_number }}</span>
                </div>
                <h3 class="law-title">{{ law.title }}</h3>
                <p class="law-content">{{ law.content.substring(0, 100) }}...</p>
                <div class="law-footer">
                  <van-tag plain type="primary" size="small">{{ law.law_type }}</van-tag>
                  <span class="law-date">{{ formatDate(law.created_at) }}</span>
                </div>
              </div>
            </van-list>
          </van-pull-refresh>
        </div>
      </van-tab>

      <van-tab title="典型案例" name="cases">
        <div class="search-bar">
          <van-search
            v-model="searchKeyword"
            placeholder="搜索案例名称、关键词"
            @search="handleSearch"
          />
        </div>

        <div class="content">
          <van-pull-refresh v-model="refreshing" @refresh="onRefresh">
            <van-list
              v-model:loading="loading"
              :finished="finished"
              finished-text="没有更多了"
              @load="onLoad"
            >
              <div
                v-for="caseItem in cases"
                :key="caseItem.id"
                class="case-item"
                @click="viewCaseDetail(caseItem)"
              >
                <h3 class="case-name">{{ caseItem.case_name }}</h3>
                <p class="case-summary">{{ caseItem.case_summary.substring(0, 80) }}...</p>
                <div class="case-footer">
                  <van-tag plain type="success" size="small">{{ caseItem.case_type }}</van-tag>
                  <van-tag v-if="caseItem.judgment_result" :type="getJudgmentType(caseItem.judgment_result)" size="small">
                    {{ caseItem.judgment_result }}
                  </van-tag>
                </div>
              </div>
            </van-list>
          </van-pull-refresh>
        </div>
      </van-tab>

      <van-tab title="法律常识" name="knowledge">
        <div class="search-bar">
          <van-search
            v-model="searchKeyword"
            placeholder="搜索法律常识"
            @search="handleSearch"
          />
        </div>

        <div class="content">
          <van-pull-refresh v-model="refreshing" @refresh="onRefresh">
            <van-list
              v-model:loading="loading"
              :finished="finished"
              finished-text="没有更多了"
              @load="onLoad"
            >
              <div
                v-for="item in knowledgeList"
                :key="item.id"
                class="knowledge-item"
                @click="viewKnowledgeDetail(item)"
              >
                <van-tag plain type="primary" size="small" class="category-tag">{{ item.category }}</van-tag>
                <h3 class="knowledge-title">{{ item.title }}</h3>
                <p class="knowledge-content">{{ item.content.substring(0, 80) }}...</p>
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
import { searchLaws, searchCases, searchKnowledge } from '@/api/knowledge'

const router = useRouter()

const activeTab = ref('laws')
const searchKeyword = ref('')
const lawType = ref('')
const refreshing = ref(false)
const loading = ref(false)
const finished = ref(false)
const laws = ref([])
const cases = ref([])
const knowledgeList = ref([])
const page = ref(0)

const lawTypeOptions = [
  { text: '全部类型', value: '' },
  { text: '民法', value: 'civil' },
  { text: '刑法', value: 'criminal' },
  { text: '行政法', value: 'administrative' },
  { text: '劳动法', value: 'labor' },
  { text: '商法', value: 'commercial' }
]

async function loadData() {
  if (finished.value) return

  loading.value = true
  try {
    const params = {
      keyword: searchKeyword.value || undefined,
      skip: page.value * 20,
      limit: 20
    }

    if (activeTab.value === 'laws') {
      if (lawType.value) params.law_type = lawType.value
      const data = await searchLaws(params)
      if (page.value === 0) laws.value = data
      else laws.value.push(...data)
      if (data.length < 20) finished.value = true
    } else if (activeTab.value === 'cases') {
      const data = await searchCases(params)
      if (page.value === 0) cases.value = data
      else cases.value.push(...data)
      if (data.length < 20) finished.value = true
    } else {
      const data = await searchKnowledge(params)
      if (page.value === 0) knowledgeList.value = data
      else knowledgeList.value.push(...data)
      if (data.length < 20) finished.value = true
    }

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
  loadData()
}

function onRefresh() {
  finished.value = false
  page.value = 0
  loadData()
}

function handleSearch() {
  page.value = 0
  finished.value = false
  loadData()
}

function viewLawDetail(law) {
  router.push({ name: 'LawDetail', params: { id: law.id } })
}

function viewCaseDetail(caseItem) {
  showToast('案例详情页开发中')
}

function viewKnowledgeDetail(item) {
  showToast('知识详情页开发中')
}

function formatDate(date) {
  return new Date(date).toLocaleDateString()
}

function getJudgmentType(result) {
  if (result.includes('胜诉')) return 'success'
  if (result.includes('败诉')) return 'danger'
  return 'primary'
}

function goBack() {
  router.back()
}
</script>

<style scoped>
.knowledge {
  background: #f5f5f5;
  min-height: 100vh;
}

.search-bar {
  background: white;
  padding: 8px 16px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.content {
  padding: 12px;
}

.law-item, .case-item, .knowledge-item {
  background: white;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;
  cursor: pointer;
  transition: all 0.3s;
}

.law-item:active, .case-item:active, .knowledge-item:active {
  transform: scale(0.98);
}

.law-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.law-name {
  font-weight: bold;
  color: #333;
}

.law-article {
  font-size: 12px;
  color: #667eea;
  background: rgba(102, 126, 234, 0.1);
  padding: 2px 8px;
  border-radius: 4px;
}

.law-title, .case-name, .knowledge-title {
  font-size: 15px;
  font-weight: bold;
  margin-bottom: 8px;
  color: #333;
}

.law-content, .case-summary, .knowledge-content {
  font-size: 13px;
  color: #666;
  line-height: 1.6;
  margin-bottom: 12px;
}

.law-footer, .case-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.law-date {
  font-size: 12px;
  color: #999;
}

.category-tag {
  margin-bottom: 8px;
}
</style>

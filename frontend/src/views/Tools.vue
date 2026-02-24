<template>
  <div class="tools page">
    <van-nav-bar
      title="辅助工具"
      left-arrow
      @click-left="goBack"
      fixed
    />

    <van-tabs v-model:active="activeTab" sticky>
      <van-tab title="法律计算器" name="calculator">
        <div class="content">
          <van-cell-group inset title="计算器类型">
            <van-cell title="利息计算" is-link @click="showInterestCalculator" />
            <van-cell title="劳动补偿计算" is-link @click="showLaborCalculator" />
            <van-cell title="交通事故赔偿" is-link @click="showAccidentCalculator" />
          </van-cell-group>

          <van-dialog v-model:show="showCalculator" :title="calculatorTitle" show-cancel-button>
            <van-form @submit="handleCalculate">
              <div class="calculator-form">
                <van-field
                  v-if="calculatorType === 'interest'"
                  v-model="calcForm.principal"
                  label="本金"
                  type="number"
                  placeholder="请输入本金"
                />
                <van-field
                  v-if="calculatorType === 'interest'"
                  v-model="calcForm.rate"
                  label="年利率(%)"
                  type="number"
                  placeholder="请输入年利率"
                />
                <van-field
                  v-if="calculatorType === 'interest'"
                  v-model="calcForm.days"
                  label="天数"
                  type="number"
                  placeholder="请输入天数"
                />
                
                <van-field
                  v-if="calculatorType === 'labor'"
                  v-model="calcForm.salary"
                  label="月工资"
                  type="number"
                  placeholder="请输入月工资"
                />
                <van-field
                  v-if="calculatorType === 'labor'"
                  v-model="calcForm.work_years"
                  label="工作年限"
                  type="number"
                  step="0.5"
                  placeholder="请输入工作年限"
                />
                
                <van-field
                  v-if="calculatorType === 'accident'"
                  v-model="calcForm.medical_expenses"
                  label="医疗费"
                  type="number"
                  placeholder="请输入医疗费"
                />
                <van-field
                  v-if="calculatorType === 'accident'"
                  v-model="calcForm.lost_wages"
                  label="误工费"
                  type="number"
                  placeholder="请输入误工费"
                />
                <van-field
                  v-if="calculatorType === 'accident'"
                  v-model="calcForm.disability_level"
                  label="残疾等级(1-10)"
                  type="number"
                  placeholder="请输入残疾等级"
                />

                <van-button
                  round
                  block
                  type="primary"
                  native-type="submit"
                  :loading="loading"
                  class="calc-btn"
                >
                  计算
                </van-button>
              </div>
            </van-form>
          </van-dialog>

          <div v-if="calcResult" class="result-card">
            <h3>计算结果</h3>
            <div class="result-value">¥{{ calcResult.result }}</div>
            <div class="result-breakdown">
              <p v-for="(value, key) in calcResult.breakdown" :key="key">
                {{ key }}: {{ value }}
              </p>
            </div>
            <p class="result-note">{{ calcResult.notes }}</p>
          </div>
        </div>
      </van-tab>

      <van-tab title="法律日历" name="calendar">
        <div class="content">
          <van-cell-group inset title="重要日期提醒">
            <van-cell title="诉讼时效提醒" value="一般3年" />
            <van-cell title="劳动仲裁时效" value="1年" />
            <van-cell title="行政复议期限" value="60天" />
          </van-cell-group>

          <van-cell-group inset title="添加提醒" class="mt-16">
            <van-field
              v-model="eventForm.title"
              label="事件名称"
              placeholder="请输入事件名称"
            />
            <van-field
              v-model="eventForm.event_type"
              label="事件类型"
              placeholder="请输入事件类型"
            />
            <van-field
              v-model="eventForm.event_date"
              label="日期"
              type="date"
              placeholder="请选择日期"
            />
            <van-button
              round
              block
              type="primary"
              @click="addEvent"
              class="event-btn"
            >
              添加提醒
            </van-button>
          </van-cell-group>

          <div v-if="events.length > 0" class="events-list">
            <h3>我的提醒</h3>
            <div
              v-for="event in events"
              :key="event.id"
              class="event-item"
            >
              <div class="event-info">
                <h4>{{ event.title }}</h4>
                <p>{{ event.event_type }}</p>
                <p class="event-date">{{ formatDate(event.created_at) }}</p>
              </div>
            </div>
          </div>
        </div>
      </van-tab>

      <van-tab title="我的收藏" name="favorites">
        <div class="content">
          <van-pull-refresh v-model="refreshing" @refresh="onRefresh">
            <van-list
              v-model:loading="loading"
              :finished="finished"
              finished-text="没有更多了"
              @load="onLoad"
            >
              <div
                v-for="item in favorites"
                :key="item.id"
                class="favorite-item"
              >
                <div class="favorite-info">
                  <van-tag plain type="primary" size="small">{{ item.item_type }}</van-tag>
                  <h4>{{ item.item_name }}</h4>
                  <p class="favorite-date">{{ formatDate(item.created_at) }}</p>
                </div>
                <van-button size="small" type="danger" @click="deleteFavorite(item.id)">删除</van-button>
              </div>
            </van-list>
          </van-pull-refresh>
        </div>
      </van-tab>
    </van-tabs>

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
import { calculateInterest, calculateLaborCompensation, calculateAccidentCompensation } from '@/api/tools'
import { addCalendarEvent, getCalendarEvents, getFavorites, deleteFavorite as deleteFavoriteApi } from '@/api/tools'

const router = useRouter()

const activeTab = ref('calculator')
const loading = ref(false)
const refreshing = ref(false)
const finished = ref(false)
const showCalculator = ref(false)
const calculatorType = ref('')
const calculatorTitle = ref('')
const calcResult = ref(null)
const events = ref([])
const favorites = ref([])
const page = ref(0)

const calcForm = ref({
  principal: '',
  rate: '',
  days: '',
  salary: '',
  work_years: '',
  medical_expenses: '',
  lost_wages: '',
  disability_level: ''
})

const eventForm = ref({
  title: '',
  event_type: '',
  event_date: ''
})

function showInterestCalculator() {
  calculatorType.value = 'interest'
  calculatorTitle.value = '利息计算'
  showCalculator.value = true
  calcResult.value = null
}

function showLaborCalculator() {
  calculatorType.value = 'labor'
  calculatorTitle.value = '劳动补偿计算'
  showCalculator.value = true
  calcResult.value = null
}

function showAccidentCalculator() {
  calculatorType.value = 'accident'
  calculatorTitle.value = '交通事故赔偿计算'
  showCalculator.value = true
  calcResult.value = null
}

async function handleCalculate() {
  loading.value = true
  try {
    let result
    
    const data = {}
    
    if (calculatorType.value === 'interest') {
      data.principal = parseFloat(calcForm.value.principal)
      data.rate = parseFloat(calcForm.value.rate)
      data.days = parseInt(calcForm.value.days)
      result = await calculateInterest(data)
    } else if (calculatorType.value === 'labor') {
      data.salary = parseFloat(calcForm.value.salary)
      data.work_years = parseFloat(calcForm.value.work_years)
      result = await calculateLaborCompensation(data)
    } else if (calculatorType.value === 'accident') {
      data.medical_expenses = parseFloat(calcForm.value.medical_expenses)
      data.lost_wages = parseFloat(calcForm.value.lost_wages)
      data.disability_level = parseInt(calcForm.value.disability_level)
      result = await calculateAccidentCompensation(data)
    }
    
    calcResult.value = result
    showSuccessToast('计算成功')
  } catch (error) {
    showToast({
      type: 'fail',
      message: error.response?.data?.detail || '计算失败'
    })
  } finally {
    loading.value = false
  }
}

async function addEvent() {
  if (!eventForm.value.title || !eventForm.value.event_date) {
    showToast('请填写完整信息')
    return
  }

  loading.value = true
  try {
    await addCalendarEvent(eventForm.value)
    showSuccessToast('添加成功')
    eventForm.value = { title: '', event_type: '', event_date: '' }
    loadEvents()
  } catch (error) {
    showToast({
      type: 'fail',
      message: '添加失败'
    })
  } finally {
    loading.value = false
  }
}

async function loadEvents() {
  try {
    const data = await getCalendarEvents()
    events.value = data
  } catch (error) {
    console.error('加载事件失败', error)
  }
}

async function loadFavorites() {
  if (finished.value) return

  loading.value = true
  try {
    const data = await getFavorites({ skip: page.value * 20, limit: 20 })
    if (page.value === 0) favorites.value = data
    else favorites.value.push(...data)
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
  loadFavorites()
}

function onRefresh() {
  finished.value = false
  page.value = 0
  loadFavorites()
}

async function deleteFavorite(id) {
  try {
    await deleteFavoriteApi(id)
    showSuccessToast('删除成功')
    onRefresh()
  } catch (error) {
    showToast({
      type: 'fail',
      message: '删除失败'
    })
  }
}

function formatDate(date) {
  return new Date(date).toLocaleDateString()
}

function goBack() {
  router.back()
}

function handleTabChange(index) {
  const paths = ['/', '/chat', '/consultation', '/profile']
  router.push(paths[index])
}

loadEvents()
</script>

<style scoped>
.tools {
  background: #f5f5f5;
  min-height: 100vh;
}

.content {
  padding: 16px;
}

.calculator-form {
  padding: 20px;
}

.calc-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  height: 44px;
  margin-top: 16px;
}

.result-card {
  background: white;
  border-radius: 12px;
  padding: 20px;
  margin-top: 16px;
}

.result-card h3 {
  font-size: 16px;
  margin-bottom: 12px;
  color: #333;
}

.result-value {
  font-size: 28px;
  font-weight: bold;
  color: #667eea;
  margin-bottom: 16px;
}

.result-breakdown p {
  font-size: 14px;
  color: #666;
  margin-bottom: 8px;
}

.result-note {
  font-size: 12px;
  color: #999;
  margin-top: 12px;
  padding-top: 12px;
  border-top: 1px solid #eee;
}

.mt-16 {
  margin-top: 16px;
}

.event-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  height: 44px;
  margin-top: 16px;
}

.events-list {
  margin-top: 20px;
}

.events-list h3 {
  font-size: 16px;
  margin-bottom: 12px;
  color: #333;
}

.event-item {
  background: white;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.event-info h4 {
  font-size: 14px;
  margin-bottom: 4px;
  color: #333;
}

.event-info p {
  font-size: 12px;
  color: #666;
  margin-bottom: 2px;
}

.event-date {
  color: #999;
}

.favorite-item {
  background: white;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.favorite-info h4 {
  font-size: 14px;
  margin-bottom: 4px;
  color: #333;
}

.favorite-info p {
  font-size: 12px;
  color: #666;
  margin-bottom: 2px;
}

.favorite-date {
  color: #999;
}
</style>

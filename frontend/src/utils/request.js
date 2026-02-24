// 导入axios，用于发送HTTP请求
import axios from 'axios'
// 导入ElementPlus的消息提示组件
import { ElMessage } from 'element-plus'
// 导入token相关的工具函数
import { getToken, removeToken } from '@/utils/auth'

// 创建axios实例
// baseURL：基础URL，所有请求都会加上这个前缀
// timeout：请求超时时间，设置为30秒
const request = axios.create({
  baseURL: '/api',
  timeout: 30000
})

// 请求拦截器
// 在每个请求发送前自动执行
request.interceptors.request.use(
  config => {
    // 从本地存储中获取token
    const token = getToken()
    // 如果存在token，将其添加到请求头
    // Authorization格式为：Bearer {token}
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    // 返回配置，继续发送请求
    return config
  },
  error => {
    // 请求配置错误，直接拒绝
    return Promise.reject(error)
  }
)

// 响应拦截器
// 在收到响应后自动执行
request.interceptors.response.use(
  response => {
    // 成功响应，直接返回响应数据
    return response.data
  },
  error => {
    // 错误处理
    if (error.response) {
      // 获取HTTP状态码
      const { status } = error.response
      
      // 根据不同的状态码显示不同的错误提示
      if (status === 401) {
        // 401：未授权，token过期或无效
        ElMessage.error('登录已过期，请重新登录')
        // 删除本地存储的token
        removeToken()
        // 跳转到登录页
        window.location.href = '/login'
      } else if (status === 403) {
        // 403：禁止访问，没有权限
        ElMessage.error('没有权限访问')
      } else if (status === 404) {
        // 404：未找到，请求的资源不存在
        ElMessage.error('请求的资源不存在')
      } else if (status === 500) {
        // 500：服务器内部错误
        ElMessage.error('服务器错误')
      } else {
        // 其他错误，显示后端返回的错误详情
        ElMessage.error(error.response.data?.detail || '请求失败')
      }
    } else {
      // 网络错误，如断网、跨域等
      ElMessage.error('网络错误，请检查网络连接')
    }
    
    // 返回被拒绝的Promise，让调用者可以捕获错误
    return Promise.reject(error)
  }
)

// 导出配置好的axios实例
export default request

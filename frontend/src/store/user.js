// 导入defineStore函数，用于创建Pinia状态管理store
import { defineStore } from 'pinia'
// 导入认证相关的API函数
import { login, register, getUserInfo } from '@/api/auth'
// 导入token和用户信息相关的工具函数
import { getToken, setToken, removeToken, setUser, removeUser, getUser } from '@/utils/auth'

// 创建用户状态管理store
// store的id为'user'
export const useUserStore = defineStore('user', {
  // 定义store的初始状态
  state: () => ({
    token: getToken() || '',      // 访问令牌，从Cookie中读取，不存在则为空字符串
    userInfo: getUser() || null     // 用户信息，从Cookie中读取，不存在则为null
  }),
  
  // 定义计算属性（getters）
  getters: {
    // 检查用户是否已登录
    // @param state: store的状态
    // @return: 返回true表示已登录，false表示未登录
    isLoggedIn: (state) => !!state.token
  },
  
  // 定义操作方法（actions）
  actions: {
    // 登录操作方法
    // @param loginData: 包含username和password的登录数据
    // @return: 返回登录响应数据
    async loginAction(loginData) {
      try {
        // 调用登录API
        const res = await login(loginData)
        // 保存token到store
        this.token = res.access_token
        // 保存token到Cookie
        setToken(res.access_token)
        
        // 获取并保存用户信息
        await this.fetchUserInfo()
        return res
      } catch (error) {
        // 登录失败，抛出错误
        throw error
      }
    },
    
    // 注册操作方法
    // @param registerData: 包含用户注册信息的数据
    // @return: 返回注册响应数据
    async registerAction(registerData) {
      try {
        // 调用注册API
        const res = await register(registerData)
        return res
      } catch (error) {
        // 注册失败，抛出错误
        throw error
      }
    },
    
    // 获取用户信息操作方法
    // @return: 返回用户信息数据
    async fetchUserInfo() {
      try {
        // 调用获取用户信息API
        const res = await getUserInfo()
        // 保存用户信息到store
        this.userInfo = res
        // 保存用户信息到Cookie
        setUser(res)
        return res
      } catch (error) {
        // 获取失败，抛出错误
        throw error
      }
    },
    
    // 登出操作方法
    logout() {
      // 清空store中的token
      this.token = ''
      // 清空store中的用户信息
      this.userInfo = null
      // 删除Cookie中的token
      removeToken()
      // 删除Cookie中的用户信息
      removeUser()
    }
  }
})

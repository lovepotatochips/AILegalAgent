// 导入js-cookie库，用于操作浏览器的Cookie
import Cookies from 'js-cookie'

// 定义存储在Cookie中的token键名
const TOKEN_KEY = 'ailegalagent_token'
// 定义存储在Cookie中的用户信息键名
const USER_KEY = 'ailegalagent_user'

// 获取访问令牌函数
// @return: 返回存储的token，不存在则返回undefined
export function getToken() {
  return Cookies.get(TOKEN_KEY)
}

// 设置访问令牌函数
// @param token: 要存储的访问令牌
// @return: 返回cookie对象
export function setToken(token) {
  return Cookies.set(TOKEN_KEY, token)
}

// 删除访问令牌函数
// @return: 返回cookie对象
export function removeToken() {
  return Cookies.remove(TOKEN_KEY)
}

// 获取用户信息函数
// @return: 返回用户信息对象，不存在则返回null
export function getUser() {
  // 从Cookie中获取用户信息字符串
  const userStr = Cookies.get(USER_KEY)
  // 如果存在则解析为JSON对象，否则返回null
  return userStr ? JSON.parse(userStr) : null
}

// 设置用户信息函数
// @param user: 要存储的用户信息对象
// @return: 返回cookie对象
export function setUser(user) {
  // 将用户对象序列化为JSON字符串后存储
  return Cookies.set(USER_KEY, JSON.stringify(user))
}

// 删除用户信息函数
// @return: 返回cookie对象
export function removeUser() {
  return Cookies.remove(USER_KEY)
}

// 检查是否已登录函数
// @return: 返回true表示已登录，false表示未登录
export function isLoggedIn() {
  // !!操作符将值转换为布尔值，token存在返回true，否则返回false
  return !!getToken()
}

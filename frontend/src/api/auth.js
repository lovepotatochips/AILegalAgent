// 导入配置好的axios实例
import request from '@/utils/request'

// 用户登录函数
// @param data: 包含username和password的登录信息
// @return: 返回包含access_token的Promise
export function login(data) {
  // 创建FormData对象，用于表单数据提交
  const formData = new FormData()
  // 添加用户名字段
  formData.append('username', data.username)
  // 添加密码字段
  formData.append('password', data.password)
  
  // 发送登录请求
  return request({
    url: '/auth/login',      // 登录接口路径
    method: 'post',         // 请求方法
    data: formData          // 请求数据
  })
}

// 用户注册函数
// @param data: 包含用户注册信息的对象
// @return: 返回创建的用户信息的Promise
export function register(data) {
  // 发送注册请求
  return request({
    url: '/auth/register',   // 注册接口路径
    method: 'post',          // 请求方法
    data: data               // 请求数据
  })
}

// 获取当前用户信息函数
// @return: 返回当前登录用户信息的Promise
export function getUserInfo() {
  // 发送获取用户信息请求
  return request({
    url: '/auth/me',        // 获取用户信息接口路径
    method: 'get'           // 请求方法
  })
}

// 导入配置好的axios实例
import request from '@/utils/request'

// 计算利息函数
// @param data: 包含本金、利率、天数等计算参数
// @return: 返回利息计算结果的Promise
export function calculateInterest(data) {
  return request({
    url: '/tools/calculator/interest',  // 利息计算接口路径
    method: 'post',                       // 请求方法
    data: data                            // 请求数据
  })
}

// 计算劳动补偿函数
// @param data: 包含工资、工作年限等计算参数
// @return: 返回劳动补偿计算结果的Promise
export function calculateLaborCompensation(data) {
  return request({
    url: '/tools/calculator/labor',    // 劳动补偿计算接口路径
    method: 'post',                       // 请求方法
    data: data                            // 请求数据
  })
}

// 计算交通事故赔偿函数
// @param data: 包含残疾等级、医疗费用等计算参数
// @return: 返回交通事故赔偿计算结果的Promise
export function calculateAccidentCompensation(data) {
  return request({
    url: '/tools/calculator/accident', // 交通事故赔偿计算接口路径
    method: 'post',                       // 请求方法
    data: data                            // 请求数据
  })
}

// 获取日历事件列表函数
// @return: 返回日历事件列表的Promise
export function getCalendarEvents() {
  return request({
    url: '/tools/calendar/events',     // 获取日历事件接口路径
    method: 'get'                        // 请求方法
  })
}

// 添加日历事件函数
// @param data: 包含事件标题、类型、日期等信息
// @return: 返回添加结果的Promise
export function addCalendarEvent(data) {
  return request({
    url: '/tools/calendar/events',     // 添加日历事件接口路径
    method: 'post',                       // 请求方法
    data: data                            // 请求数据
  })
}

// 获取收藏列表函数
// @param params: 查询参数，包含skip和limit用于分页
// @return: 返回收藏列表的Promise
export function getFavorites(params) {
  return request({
    url: '/tools/favorites',          // 获取收藏列表接口路径
    method: 'get',                        // 请求方法
    params: params                       // 查询参数
  })
}

// 添加收藏函数
// @param data: 包含收藏类型和目标ID等信息
// @return: 返回添加结果的Promise
export function addFavorite(data) {
  return request({
    url: '/tools/favorites',          // 添加收藏接口路径
    method: 'post',                       // 请求方法
    params: data                         // 查询参数（作为params发送）
  })
}

// 删除收藏函数
// @param favoriteId: 收藏ID
// @return: 返回删除结果的Promise
export function deleteFavorite(favoriteId) {
  return request({
    url: `/tools/favorites/${favoriteId}`, // 删除收藏接口路径
    method: 'delete'                          // 请求方法
  })
}

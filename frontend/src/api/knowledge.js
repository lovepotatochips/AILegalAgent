// 导入配置好的axios实例
import request from '@/utils/request'

// 搜索法律条文函数
// @param params: 查询参数，包含keyword、law_type、skip、limit
// @return: 返回法律条文列表的Promise
export function searchLaws(params) {
  // 发送搜索法律条文请求
  return request({
    url: '/knowledge/laws',     // 搜索法律条文接口路径
    method: 'get',               // 请求方法
    params: params               // 查询参数
  })
}

// 获取法条详情函数
// @param lawId: 法条ID
// @return: 返回法条详情的Promise
export function getLawDetail(lawId) {
  // 发送获取法条详情请求
  return request({
    url: `/knowledge/laws/${lawId}`,  // 获取法条详情接口路径
    method: 'get'                      // 请求方法
  })
}

// 搜索案例函数
// @param params: 查询参数，包含keyword、case_type、region、skip、limit
// @return: 返回案例列表的Promise
export function searchCases(params) {
  // 发送搜索案例请求
  return request({
    url: '/knowledge/cases',    // 搜索案例接口路径
    method: 'get',               // 请求方法
    params: params               // 查询参数
  })
}

// 搜索知识函数
// @param params: 查询参数，包含keyword、category、skip、limit
// @return: 返回知识列表的Promise
export function searchKnowledge(params) {
  // 发送搜索知识请求
  return request({
    url: '/knowledge/knowledge', // 搜索知识接口路径
    method: 'get',                // 请求方法
    params: params                // 查询参数
  })
}

// 导入配置好的axios实例
import request from '@/utils/request'

// 提交普通法律咨询函数
// @param data: 包含咨询问题、类别、上下文等信息
// @return: 返回咨询结果的Promise
export function consult(data) {
  return request({
    url: '/consultation/consult',  // 普通咨询接口路径
    method: 'post',                // 请求方法
    data: data                     // 请求数据
  })
}

// 提交深度法律咨询函数
// @param data: 包含咨询问题、类别、上下文等信息
// @return: 返回深度咨询结果的Promise
export function deepConsult(data) {
  return request({
    url: '/consultation/deep-consult',  // 深度咨询接口路径
    method: 'post',                        // 请求方法
    data: data                             // 请求数据
  })
}

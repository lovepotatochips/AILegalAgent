// 导入配置好的axios实例
import request from '@/utils/request'

// 发送聊天消息函数
// @param data: 包含消息内容和对话ID的聊天请求
// @return: 返回AI响应消息的Promise
export function sendMessage(data) {
  // 发送聊天消息请求
  return request({
    url: '/chat/send',          // 发送消息接口路径
    method: 'post',             // 请求方法
    data: data                  // 请求数据
  })
}

// 获取对话列表函数
// @param params: 查询参数，包含skip和limit用于分页
// @return: 返回对话列表的Promise
export function getConversations(params) {
  // 发送获取对话列表请求
  return request({
    url: '/chat/conversations',  // 获取对话列表接口路径
    method: 'get',             // 请求方法
    params: params             // 查询参数
  })
}

// 获取对话消息列表函数
// @param conversationId: 对话ID
// @return: 返回对话消息列表的Promise
export function getMessages(conversationId) {
  // 发送获取对话消息列表请求
  return request({
    url: `/chat/conversations/${conversationId}/messages`,  // 获取消息列表接口路径
    method: 'get'                                             // 请求方法
  })
}

// 删除对话函数
// @param conversationId: 对话ID
// @return: 返回删除结果的Promise
export function deleteConversation(conversationId) {
  // 发送删除对话请求
  return request({
    url: `/chat/conversations/${conversationId}`,  // 删除对话接口路径
    method: 'delete'                            // 请求方法
  })
}

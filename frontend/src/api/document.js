// 导入配置好的axios实例
import request from '@/utils/request'

// 获取文书模板列表函数
// @param params: 查询参数，包含category、skip、limit
// @return: 返回文书模板列表的Promise
export function getDocumentTemplates(params) {
  return request({
    url: '/document/templates',     // 获取模板列表接口路径
    method: 'get',                     // 请求方法
    params: params                     // 查询参数
  })
}

// 获取文书模板详情函数
// @param templateId: 模板ID
// @return: 返回模板详情的Promise
export function getTemplateDetail(templateId) {
  return request({
    url: `/document/templates/${templateId}`,  // 获取模板详情接口路径
    method: 'get'                                  // 请求方法
  })
}

// 生成法律文书函数
// @param data: 包含模板ID和填写内容
// @return: 返回生成结果的Promise
export function generateDocument(data) {
  return request({
    url: '/document/generate',    // 生成文书接口路径
    method: 'post',                   // 请求方法
    data: data                        // 请求数据
  })
}

// 优化法律文书函数
// @param data: 包含要优化的文书内容
// @return: 返回优化结果的Promise
export function optimizeDocument(data) {
  return request({
    url: '/document/optimize',     // 优化文书接口路径
    method: 'post',                   // 请求方法
    data: data                        // 请求数据
  })
}

// 上传法律文书函数
// @param file: 要上传的文件对象
// @return: 返回上传结果的Promise
export function uploadDocument(file) {
  // 创建FormData对象，用于文件上传
  const formData = new FormData()
  // 添加文件字段
  formData.append('file', file)
  
  return request({
    url: '/document/upload',          // 上传文书接口路径
    method: 'post',                     // 请求方法
    data: formData,                      // FormData数据
    headers: {
      'Content-Type': 'multipart/form-data'  // 设置内容类型为表单数据
    }
  })
}

// 获取我的文书列表函数
// @param params: 查询参数，包含skip和limit用于分页
// @return: 返回文书列表的Promise
export function getMyDocuments(params) {
  return request({
    url: '/document/my-documents', // 获取我的文书列表接口路径
    method: 'get',                      // 请求方法
    params: params                      // 查询参数
  })
}

// 获取文书详情函数
// @param documentId: 文书ID
// @return: 返回文书详情的Promise
export function getDocumentDetail(documentId) {
  return request({
    url: `/document/documents/${documentId}`,  // 获取文书详情接口路径
    method: 'get'                                    // 请求方法
  })
}

// 删除法律文书函数
// @param documentId: 文书ID
// @return: 返回删除结果的Promise
export function deleteDocument(documentId) {
  return request({
    url: `/document/documents/${documentId}`,  // 删除文书接口路径
    method: 'delete'                                  // 请求方法
  })
}

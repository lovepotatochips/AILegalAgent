// 导入配置好的axios实例
import request from '@/utils/request'

// 提交合规审核函数
// @param data: 包含审核类型、目标类型、目标名称和内容
// @return: 返回审核结果的Promise
export function checkCompliance(data) {
  return request({
    url: '/compliance/check',     // 合规审核接口路径
    method: 'post',                   // 请求方法
    data: data                        // 请求数据
  })
}

// 上传文件进行合规审核函数
// @param file: 要审核的文件对象
// @param checkType: 审核类型
// @return: 返回审核结果的Promise
export function uploadCheck(file, checkType) {
  // 创建FormData对象，用于文件上传
  const formData = new FormData()
  // 添加文件字段
  formData.append('file', file)
  // 添加审核类型字段
  formData.append('check_type', checkType)
  
  return request({
    url: '/compliance/upload-check',  // 上传审核接口路径
    method: 'post',                          // 请求方法
    data: formData,                           // FormData数据
    headers: {
      'Content-Type': 'multipart/form-data'  // 设置内容类型为表单数据
    }
  })
}

// 获取合规审核列表函数
// @param params: 查询参数，包含skip和limit用于分页
// @return: 返回审核列表的Promise
export function getComplianceChecks(params) {
  return request({
    url: '/compliance/checks',     // 获取审核列表接口路径
    method: 'get',                      // 请求方法
    params: params                      // 查询参数
  })
}

// 获取合规审核报告列表函数
// @param checkId: 审核ID
// @return: 返回审核报告列表的Promise
export function getComplianceReports(checkId) {
  return request({
    url: `/compliance/checks/${checkId}/reports`,  // 获取审核报告列表接口路径
    method: 'get'                                          // 请求方法
  })
}

// 获取合规审核详情函数
// @param checkId: 审核ID
// @return: 返回审核详情的Promise
export function getComplianceCheckDetail(checkId) {
  return request({
    url: `/compliance/checks/${checkId}`,  // 获取审核详情接口路径
    method: 'get'                                  // 请求方法
  })
}

// 删除合规审核函数
// @param checkId: 审核ID
// @return: 返回删除结果的Promise
export function deleteComplianceCheck(checkId) {
  return request({
    url: `/compliance/checks/${checkId}`,  // 删除审核接口路径
    method: 'delete'                             // 请求方法
  })
}

# 导入Session类型，用于数据库会话
from sqlalchemy.orm import Session
# 导入文书相关的数据模型
from app.schemas.document import DocumentRequest, DocumentOptimizeRequest, DocumentResponse
# 导入文书相关的数据模型
from app.models.document import Document, DocumentTemplate, DocumentStatus
# 导入datetime类型，用于时间处理
from datetime import datetime


// 文书服务类
// 处理法律文书的生成和优化
class DocumentService:
    def __init__(self, db: Session):
        // 保存数据库会话，用于后续的数据库操作
        self.db = db

    // 生成文书方法
    // 根据模板或自定义内容生成法律文书
    // @param request: 文书生成请求
    // @param user_id: 用户ID
    // @return: 返回生成的文书
    async def generate_document(self, request: DocumentRequest, user_id: int) -> DocumentResponse:
        // 如果指定了模板ID，使用模板生成
        if request.template_id:
            // 查询模板
            template = self.db.query(DocumentTemplate).filter(
                DocumentTemplate.id == request.template_id
            ).first()
            
            // 模板不存在，抛出异常
            if not template:
                from fastapi import HTTPException
                raise HTTPException(status_code=404, detail="模板不存在")
            
            // 填充模板内容
            content = self._fill_template(template.template_content, request.fields)
            // 增加模板使用次数
            template.usage_count += 1
            self.db.commit()
        // 如果指定了自定义内容，使用自定义内容
        elif request.custom_content:
            content = request.custom_content
        // 否则根据文档类型生成默认内容
        else:
            content = self._generate_default_content(request.document_type, request.fields)
        
        // 创建文书对象
        document = Document(
            user_id=user_id,                            // 用户ID
            template_id=request.template_id,           // 模板ID
            document_type=request.document_type,       // 文书类型
            title=request.title,                       // 文书标题
            content=content,                           // 文书内容
            status=DocumentStatus.GENERATED            // 文书状态为已生成
        )
        
        // 将文书添加到数据库
        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)
        
        // 返回文书对象
        return document

    // 优化文书方法
    // 分析文书内容并提供优化建议
    // @param request: 文书优化请求
    // @param user_id: 用户ID
    // @return: 返回优化结果
    async def optimize_document(self, request: DocumentOptimizeRequest, user_id: int) -> dict:
        // 分析文书内容，生成优化建议
        suggestions = self._analyze_document(request.original_content)
        
        // 应用优化建议，生成优化后的内容
        optimized_content = self._apply_suggestions(request.original_content, suggestions)
        
        // 查询要优化的文书
        document = self.db.query(Document).filter(
            Document.id == request.document_id,
            Document.user_id == user_id
        ).first()
        
        // 如果文书存在，更新文书内容
        if document:
            document.optimization_suggestions = str(suggestions)  // 保存优化建议
            document.content = optimized_content                   // 更新文书内容
            document.status = DocumentStatus.OPTIMIZED          // 状态为已优化
            document.updated_at = datetime.utcnow()              // 更新时间
            self.db.commit()
        
        // 返回优化结果
        return {
            "original_content": request.original_content,    // 原始内容
            "optimized_content": optimized_content,          // 优化后内容
            "suggestions": suggestions                        // 优化建议
        }

    // 填充模板方法
    // 将字段值填充到模板中
    // @param template: 模板内容
    // @param fields: 字段字典
    // @return: 返回填充后的内容
    def _fill_template(self, template: str, fields: dict) -> str:
        // 复制模板内容
        content = template
        // 遍历字段，将占位符替换为实际值
        for key, value in fields.items():
            content = content.replace(f"{{{key}}}", str(value))
        // 返回填充后的内容
        return content

    // 生成默认内容方法
    // 根据文档类型生成默认内容
    // @param doc_type: 文档类型
    // @param fields: 字段字典
    // @return: 返回生成的默认内容
    def _generate_default_content(self, doc_type: str, fields: dict) -> str:
        // 定义不同类型的模板
        templates = {
            "iou": self._iou_template(fields),        // 借条模板
            "contract": self._contract_template(fields),  // 合同模板
            "agreement": self._agreement_template(fields),  // 协议模板
        }
        
        // 返回对应类型的模板内容，不存在则返回通用内容
        return templates.get(doc_type, f"生成的{doc_type}文档内容...")

    // 借条模板方法
    // 生成借条格式的文书
    // @param fields: 字段字典
    // @return: 返回借条内容
    def _iou_template(self, fields: dict) -> str:
        return f"""借条

今借到 {fields.get('lender', '')} 人民币 {fields.get('amount', '')} 元（大写：{fields.get('amount_cn', '')}），用于 {fields.get('purpose', '')}。

借款期限自 {fields.get('start_date', '')} 起至 {fields.get('end_date', '')} 止。

利息按年利率 {fields.get('interest_rate', '')}% 计算。

如到期未还，愿承担相应法律责任。

此据。

借款人：{fields.get('borrower', '')}
身份证号：{fields.get('borrower_id', '')}
联系电话：{fields.get('borrower_phone', '')}

日期：{fields.get('date', '')}

【温馨提示】本借条仅供参考，实际使用前建议咨询专业律师，确保符合法律规定。"""

    // 合同模板方法
    // 生成合同格式的文书
    // @param fields: 字段字典
    // @return: 返回合同内容
    def _contract_template(self, fields: dict) -> str:
        return f"""合同

甲方：{fields.get('party_a', '')}
乙方：{fields.get('party_b', '')}

根据《中华人民共和国民法典》及相关法律法规，甲乙双方本着平等、自愿、公平、诚实信用的原则，经友好协商，就 {fields.get('subject', '')} 达成如下协议：

第一条 {fields.get('clause1', '')}
第二条 {fields.get('clause2', '')}
第三条 {fields.get('clause3', '')}

本合同一式两份，甲乙双方各执一份，具有同等法律效力。

甲方（签字）：{fields.get('party_a', '')}
乙方（签字）：{fields.get('party_b', '')}

签订日期：{fields.get('date', '')}

【温馨提示】本合同模板仅供参考，具体条款需根据实际情况调整，建议咨询专业律师。"""

    // 协议模板方法
    // 生成协议格式的文书
    // @param fields: 字段字典
    // @return: 返回协议内容
    def _agreement_template(self, fields: dict) -> str:
        return f"""协议书

甲方：{fields.get('party_a', '')}
乙方：{fields.get('party_b', '')}

为明确双方权利义务，经协商一致，达成如下协议：

一、{fields.get('item1', '')}
二、{fields.get('item2', '')}
三、{fields.get('item3', '')}

本协议自双方签字之日起生效。

甲方：{fields.get('party_a', '')}
乙方：{fields.get('party_b', '')}

日期：{fields.get('date', '')}

【温馨提示】本协议仅供参考，具体内容需根据实际情况调整。"""

    // 分析文书方法
    // 分析文书内容，生成优化建议
    // @param content: 文书内容
    // @return: 返回建议列表
    def _analyze_document(self, content: str) -> list:
        // 初始化建议列表
        suggestions = []
        
        // 检查是否缺少当事人信息
        if "甲方" not in content and "乙方" not in content:
            suggestions.append({
                "type": "missing",
                "level": "high",
                "message": "缺少当事人信息，应明确甲乙双方身份",
                "suggestion": "建议添加：甲方（名称）、乙方（名称）等当事人信息"
            })
        
        // 检查是否缺少身份信息
        if "身份证号" not in content and "统一社会信用代码" not in content:
            suggestions.append({
                "type": "missing",
                "level": "high",
                "message": "缺少身份信息，应添加身份证号或统一社会信用代码",
                "suggestion": "建议添加当事人身份证号或企业统一社会信用代码"
            })
        
        // 检查是否缺少日期信息
        if "日期" not in content and "年" not in content:
            suggestions.append({
                "type": "missing",
                "level": "high",
                "message": "缺少日期信息，应明确签订或生效日期",
                "suggestion": "建议添加：签订日期、生效日期等时间信息"
            })
        
        // 检查是否缺少地址信息
        if "地址" not in content and "住址" not in content:
            suggestions.append({
                "type": "missing",
                "level": "medium",
                "message": "缺少地址信息",
                "suggestion": "建议添加当事人联系地址或住所地"
            })
        
        // 检查是否缺少联系方式
        if "电话" not in content and "手机" not in content:
            suggestions.append({
                "type": "missing",
                "level": "medium",
                "message": "缺少联系方式",
                "suggestion": "建议添加当事人联系电话"
            })
        
        // 检查是否缺少违约责任条款
        if "违约" not in content and "责任" not in content:
            suggestions.append({
                "type": "suggestion",
                "level": "medium",
                "message": "建议添加违约责任条款",
                "suggestion": "违约责任条款应明确违约情形、违约金、赔偿方式等"
            })
        
        // 检查是否缺少争议解决条款
        if "争议解决" not in content and "仲裁" not in content and "诉讼" not in content:
            suggestions.append({
                "type": "suggestion",
                "level": "medium",
                "message": "建议添加争议解决条款",
                "suggestion": "争议解决方式包括协商、仲裁、诉讼等"
            })
        
        // 检查是否缺少金额信息
        if "金额" not in content and "元" not in content and "万元" not in content:
            suggestions.append({
                "type": "suggestion",
                "level": "medium",
                "message": "建议明确金额信息",
                "suggestion": "金额应包含大写和小写形式"
            })
        
        // 检查是否缺少法律条文引用
        if "法律" not in content and "民法典" not in content and "合同法" not in content:
            suggestions.append({
                "type": "suggestion",
                "level": "low",
                "message": "建议引用相关法律条文",
                "suggestion": "可引用《民法典》《合同法》等相关法律"
            })
        
        // 检查是否缺少不可抗力条款
        if "免责" not in content and "不可抗力" not in content:
            suggestions.append({
                "type": "suggestion",
                "level": "low",
                "message": "建议添加不可抗力条款",
                "suggestion": "不可抗力条款可明确在不可抗力情况下的处理方式"
            })
        
        // 检查文档是否过长，建议分段
        if content.count("，") > 50:
            suggestions.append({
                "type": "format",
                "level": "low",
                "message": "文档较长，建议分段落和条款",
                "suggestion": "合理使用段落和条款编号，便于阅读和理解"
            })
        
        // 返回建议列表
        return suggestions

    // 应用建议方法
    // 将优化建议应用到文书内容中
    // @param content: 原始内容
    // @param suggestions: 建议列表
    // @return: 返回添加了建议的优化内容
    def _apply_suggestions(self, content: str, suggestions: list) -> str:
        // 复制原始内容
        optimized = content
        
        // 按优先级分类建议
        high_suggestions = [s for s in suggestions if s["level"] == "high"]
        medium_suggestions = [s for s in suggestions if s["level"] == "medium"]
        low_suggestions = [s for s in suggestions if s["level"] == "low"]
        
        // 如果有建议，添加建议头部
        if high_suggestions or medium_suggestions or low_suggestions:
            optimized += "\n\n" + "="*50
            optimized += "\n【智能优化建议】"
            optimized += "\n" + "="*50 + "\n"
        
        // 添加重要建议
        if high_suggestions:
            optimized += "\n【重要建议】\n"
            for s in high_suggestions:
                optimized += f"• {s['message']}\n"
                if s.get('suggestion'):
                    optimized += f"  建议：{s['suggestion']}\n"
        
        // 添加优化建议
        if medium_suggestions:
            optimized += "\n【优化建议】\n"
            for s in medium_suggestions:
                optimized += f"• {s['message']}\n"
                if s.get('suggestion'):
                    optimized += f"  建议：{s['suggestion']}\n"
        
        // 添加提升建议
        if low_suggestions:
            optimized += "\n【提升建议】\n"
            for s in low_suggestions:
                optimized += f"• {s['message']}\n"
                if s.get('suggestion'):
                    optimized += f"  建议：{s['suggestion']}\n"
        
        // 添加温馨提示
        optimized += "\n" + "="*50
        optimized += "\n【温馨提示】"
        optimized += "\n以上建议仅供参考，具体法律文书请咨询专业律师。"
        optimized += "\n" + "="*50 + "\n"
        
        // 返回优化后的内容
        return optimized

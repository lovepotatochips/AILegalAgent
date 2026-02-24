# 导入Session类型，用于数据库会话
from sqlalchemy.orm import Session
# 导入咨询相关的数据模型
from app.schemas.consultation import ConsultationRequest, ConsultationResponse
# 导入datetime类型，用于时间处理
from datetime import datetime


# 法律咨询服务类
// 处理用户的法律咨询请求，提供各类法律问题的解答
class ConsultationService:
    def __init__(self, db: Session):
        // 保存数据库会话，用于后续的数据库操作
        self.db = db

    // 普通咨询方法
    // 根据用户问题生成咨询回复
    // @param request: 咨询请求，包含问题内容和类别
    // @param user_id: 用户ID
    // @return: 返回咨询响应
    async def consult(self, request: ConsultationRequest, user_id: int) -> ConsultationResponse:
        // 生成咨询回复
        response = await self._generate_consultation(request)
        
        // 构建并返回咨询响应对象
        return ConsultationResponse(
            id=1,                                       // 咨询ID
            question=request.question,                   // 用户问题
            answer=response["answer"],                   // AI回答
            legal_basis=response.get("legal_basis"),     // 法律依据
            solution=response.get("solution"),          // 解决方案
            risk_warning=response.get("risk_warning"),   // 风险提示
            materials_needed=response.get("materials_needed", []),  // 所需材料
            steps=response.get("steps", []),           // 操作步骤
            is_generated=True,                          // 是否为AI生成
            created_at=datetime.now().isoformat()       // 创建时间
        )

    // 深度咨询方法
    // 提供更详细、更深入的咨询分析
    // @param request: 咨询请求
    // @param user_id: 用户ID
    // @return: 返回深度咨询结果字典
    async def deep_consult(self, request: ConsultationRequest, user_id: int) -> dict:
        // 生成深度咨询回复
        response = await self._generate_deep_consultation(request)
        // 返回深度咨询结果
        return response

    // 生成咨询回复方法
    // 根据问题类别调用相应的咨询方法
    // @param request: 咨询请求
    // @return: 返回咨询回复字典
    async def _generate_consultation(self, request: ConsultationRequest) -> dict:
        // 获取咨询类别，如果没有指定则自动推断
        category = request.category or self._infer_category(request.question)
        
        // 根据类别调用相应的咨询方法
        if category == "labor":
            return self._labor_consultation(request.question)         // 劳动咨询
        elif category == "marriage":
            return self._marriage_consultation(request.question)      // 婚姻咨询
        elif category == "debt":
            return self._debt_consultation(request.question)          // 债务咨询
        elif category == "accident":
            return self._accident_consultation(request.question)      // 事故咨询
        elif category == "housing":
            return self._housing_consultation(request.question)       // 房产咨询
        elif category == "criminal":
            return self._criminal_consultation(request.question)      // 刑事咨询
        elif category == "ip":
            return self._ip_consultation(request.question)            // 知识产权咨询
        elif category == "consumer":
            return self._consumer_consultation(request.question)      // 消费维权咨询
        elif category == "property":
            return self._housing_consultation(request.question)       // 物权咨询（房产）
        elif category == "other":
            return self._general_consultation(request.question)       // 通用咨询
        else:
            return self._general_consultation(request.question)       // 默认通用咨询

    // 推断咨询类别方法
    // 根据问题内容自动推断咨询类别
    // @param question: 用户问题
    // @return: 返回推断的咨询类别
    def _infer_category(self, question: str) -> str:
        // 将问题转为小写，便于关键词匹配
        question_lower = question.lower()
        
        // 检查劳动相关关键词
        if any(kw in question_lower for kw in ["工资", "加班", "辞退", "劳动合同", "社保"]):
            return "labor"
        // 检查婚姻家庭相关关键词
        elif any(kw in question_lower for kw in ["离婚", "抚养", "财产分割", "赡养"]):
            return "marriage"
        // 检查债务相关关键词
        elif any(kw in question_lower for kw in ["借条", "欠款", "债务", "借贷"]):
            return "debt"
        // 检查事故相关关键词
        elif any(kw in question_lower for kw in ["事故", "赔偿", "责任", "保险"]):
            return "accident"
        // 检查房产相关关键词
        elif any(kw in question_lower for kw in ["房产", "房租", "物业", "买卖", "拆迁", "产权"]):
            return "housing"
        // 检查刑事相关关键词
        elif any(kw in question_lower for kw in ["刑事", "犯罪", "判刑", "取保候审", "起诉"]):
            return "criminal"
        // 检查知识产权相关关键词
        elif any(kw in question_lower for kw in ["商标", "专利", "著作权", "版权", "侵权"]):
            return "ip"
        // 检查消费维权相关关键词
        elif any(kw in question_lower for kw in ["消费", "质量", "退货", "维权", "三包"]):
            return "consumer"
        // 默认为通用咨询
        else:
            return "general"

    // 劳动咨询方法
    // 处理劳动相关的法律咨询
    // @param question: 用户问题
    // @return: 返回劳动咨询回复
    def _labor_consultation(self, question: str) -> dict:
        return {
            "answer": f"根据您的劳动问题\"{question}\"，以下是我的建议：\n\n1. 确认劳动关系 - 保留劳动合同、工资条、考勤记录等\n2. 收集证据 - 工资流水、加班记录、工作证明\n3. 协商解决 - 先与用人单位协商\n4. 劳动仲裁 - 协商不成可申请劳动仲裁\n5. 诉讼 - 对仲裁结果不服可提起诉讼",
            "legal_basis": "《劳动法》、《劳动合同法》、《劳动争议调解仲裁法》",
            "solution": "建议先收集证据，然后与用人单位协商，协商不成可向当地劳动仲裁委员会申请仲裁。",
            "risk_warning": "注意劳动仲裁时效为1年，从知道或应当知道权利被侵害之日起计算。",
            "materials_needed": ["劳动合同", "工资条", "考勤记录", "工作证明", "协商记录"],
            "steps": ["收集证据", "协商解决", "申请仲裁", "提起诉讼"]
        }

    // 婚姻家庭咨询方法
    // 处理婚姻家庭相关的法律咨询
    // @param question: 用户问题
    // @return: 返回婚姻咨询回复
    def _marriage_consultation(self, question: str) -> dict:
        return {
            "answer": f"关于婚姻家庭问题\"{question}\"，以下是我的建议：\n\n1. 财产梳理 - 列出夫妻共同财产和个人财产\n2. 证据收集 - 保留财产凭证、债务证明\n3. 协商沟通 - 就子女抚养、财产分割达成一致\n4. 协议离婚 - 达成协议可到民政局办理\n5. 诉讼离婚 - 协商不成可向法院起诉",
            "legal_basis": "《民法典》婚姻家庭编",
            "solution": "建议先就子女抚养、财产分割等问题进行充分协商，如能达成一致可协议离婚，否则需诉讼离婚。",
            "risk_warning": "离婚涉及财产分割和子女抚养，建议谨慎处理，必要时咨询专业律师。",
            "materials_needed": ["结婚证", "身份证", "财产凭证", "债务证明", "子女出生证明"],
            "steps": ["财产梳理", "证据收集", "协商沟通", "协议/诉讼离婚", "办理手续"]
        }

    // 债务咨询方法
    // 处理债务相关的法律咨询
    // @param question: 用户问题
    // @return: 返回债务咨询回复
    def _debt_consultation(self, question: str) -> dict:
        return {
            "answer": f"关于债务问题\"{question}\"，以下是我的建议：\n\n1. 确认债权 - 保留借条、转账记录等凭证\n2. 催收证据 - 保留催收记录（短信、微信等）\n3. 协商还款 - 与债务人协商还款计划\n4. 法律途径 - 协商不成可向法院起诉\n5. 申请执行 - 判决生效后可申请强制执行",
            "legal_basis": "《民法典》合同编、借贷相关规定",
            "solution": "建议先保留完整证据，通过协商解决，协商不成可向法院起诉要求还款。",
            "risk_warning": "注意民事诉讼时效为3年，从知道或应当知道权利被侵害之日起计算。",
            "materials_needed": ["借条", "转账记录", "催收记录", "身份证明"],
            "steps": ["确认债权", "收集证据", "协商还款", "提起诉讼", "申请执行"]
        }

    // 交通事故咨询方法
    // 处理交通事故相关的法律咨询
    // @param question: 用户问题
    // @return: 返回事故咨询回复
    def _accident_consultation(self, question: str) -> dict:
        return {
            "answer": f"关于交通事故\"{question}\"，以下是我的建议：\n\n1. 保护现场 - 拍照取证，标明位置\n2. 报警处理 - 拨打122报警，等待交警处理\n3. 保险报案 - 及时向保险公司报案\n4. 就医治疗 - 如有受伤及时就医\n5. 责任认定 - 等待交警出具事故认定书\n6. 赔偿协商 - 根据责任认定协商赔偿",
            "legal_basis": "《道路交通安全法》、《民法典》侵权责任编",
            "solution": "按交警认定的责任，由保险公司在交强险和商业险范围内赔偿，不足部分由责任人承担。",
            "risk_warning": "注意及时报警和就医，保留所有单据，避免后续理赔困难。",
            "materials_needed": ["事故认定书", "医疗费票据", "误工证明", "修车费票据", "保险单"],
            "steps": ["保护现场", "报警处理", "保险报案", "就医治疗", "责任认定", "赔偿协商"]
        }

    // 通用咨询方法
    // 处理通用的法律咨询
    // @param question: 用户问题
    // @return: 返回通用咨询回复
    def _general_consultation(self, question: str) -> dict:
        return {
            "answer": f"关于您的问题\"{question}\"，我建议您提供更多详细信息，以便我能给出更准确的建议。\n\n请补充以下信息：\n1. 具体事情经过\n2. 涉及的相关方\n3. 已有的证据材料\n4. 您希望达成的目标",
            "legal_basis": "需根据具体情况确定适用法律",
            "solution": "建议补充详细信息后再进行咨询，或直接咨询专业律师。",
            "risk_warning": "复杂法律问题建议委托专业律师处理。",
            "materials_needed": ["相关证据材料", "身份证明"],
            "steps": ["补充信息", "分析问题", "制定方案", "实施维权"]
        }

    // 房产咨询方法
    // 处理房产相关的法律咨询
    // @param question: 用户问题
    // @return: 返回房产咨询回复
    def _housing_consultation(self, question: str) -> dict:
        return {
            "answer": f"关于房产问题\"{question}\"，以下是我的建议：\n\n1. 确认权属 - 核查房产证、购房合同等权属证明\n2. 收集证据 - 保留相关合同、付款凭证、沟通记录\n3. 明确争议 - 明确争议焦点和法律关系\n4. 协商解决 - 与对方协商解决争议\n5. 法律途径 - 协商不成可通过诉讼解决",
            "legal_basis": "《民法典》物权编、合同编",
            "solution": "建议先核实权属关系，收集完整证据，通过协商解决，协商不成可提起诉讼。",
            "risk_warning": "房产纠纷涉及金额通常较大，建议谨慎处理，必要时咨询专业律师。",
            "materials_needed": ["房产证", "购房合同", "付款凭证", "沟通记录", "身份证明"],
            "steps": ["确认权属", "收集证据", "协商解决", "法律途径", "执行判决"]
        }

    // 刑事咨询方法
    // 处理刑事相关的法律咨询
    // @param question: 用户问题
    // @return: 返回刑事咨询回复
    def _criminal_consultation(self, question: str) -> dict:
        return {
            "answer": f"关于刑事问题\"{question}\"，以下是我的建议：\n\n1. 了解情况 - 了解案件性质、涉案人员、涉嫌罪名\n2. 寻求辩护 - 及时委托专业律师进行辩护\n3. 配合调查 - 如实向侦查机关说明情况\n4. 申请取保 - 符合条件的可申请取保候审\n5. 刑事辩护 - 积极准备辩护材料，维护合法权益",
            "legal_basis": "《刑法》、《刑事诉讼法》",
            "solution": "刑事案件建议尽快委托专业律师介入，律师可以提供法律帮助、申请取保候审、进行辩护。",
            "risk_warning": "刑事案件后果严重，建议尽快聘请专业律师，切勿自行处理。",
            "materials_needed": ["身份证明", "涉案材料", "相关证据", "委托手续"],
            "steps": ["了解情况", "委托律师", "配合调查", "申请取保", "刑事辩护"]
        }

    // 知识产权咨询方法
    // 处理知识产权相关的法律咨询
    // @param question: 用户问题
    // @return: 返回知识产权咨询回复
    def _ip_consultation(self, question: str) -> dict:
        return {
            "answer": f"关于知识产权问题\"{question}\"，以下是我的建议：\n\n1. 确认权利 - 确认是否拥有相关知识产权（商标、专利、著作权等）\n2. 收集证据 - 保留权属证明、侵权证据、损失证明\n3. 发函警告 - 向侵权方发送律师函警告\n4. 行政投诉 - 向相关行政机关投诉举报\n5. 民事诉讼 - 提起民事诉讼要求赔偿",
            "legal_basis": "《商标法》、《专利法》、《著作权法》",
            "solution": "建议先确认权利归属，收集完整证据，通过发函警告、行政投诉、民事诉讼等方式维权。",
            "risk_warning": "知识产权维权专业性较强，建议咨询专业律师。",
            "materials_needed": ["权属证明", "侵权证据", "损失证明", "身份证明"],
            "steps": ["确认权利", "收集证据", "发函警告", "行政投诉", "民事诉讼"]
        }

    // 消费维权咨询方法
    // 处理消费维权相关的法律咨询
    // @param question: 用户问题
    // @return: 返回消费维权咨询回复
    def _consumer_consultation(self, question: str) -> dict:
        return {
            "answer": f"关于消费维权问题\"{question}\"，以下是我的建议：\n\n1. 保留证据 - 保留购物凭证、商品照片、沟通记录\n2. 协商解决 - 与商家协商解决争议\n3. 投诉举报 - 向消费者协会、市场监管部门投诉\n4. 法律途径 - 协商不成可通过诉讼解决\n5. 申请赔偿 - 符合条件的可要求三倍赔偿",
            "legal_basis": "《消费者权益保护法》、《产品质量法》",
            "solution": "建议先保留完整证据，与商家协商，协商不成可向消协或市场监管部门投诉，必要时提起诉讼。",
            "risk_warning": "注意诉讼时效，消费者权益纠纷一般适用2年诉讼时效。",
            "materials_needed": ["购物凭证", "商品照片", "沟通记录", "身份证明"],
            "steps": ["保留证据", "协商解决", "投诉举报", "法律途径", "申请赔偿"]
        }

    // 生成深度咨询回复方法
    // 在普通咨询基础上添加更详细的分析
    // @param request: 咨询请求
    // @return: 返回深度咨询回复字典
    async def _generate_deep_consultation(self, request: ConsultationRequest) -> dict:
        // 获取基础咨询回复
        base_response = await self._generate_consultation(request)
        
        // 添加深度分析内容
        base_response.update({
            "detailed_analysis": "根据您提供的情况，我们进行了深入分析...",    // 详细分析
            "case_reference": "参考类似案例...",                              // 参考案例
            "action_plan": ["步骤1", "步骤2", "步骤3"],                         // 行动计划
            "time_estimates": {"preparation": "1-2周", "process": "2-6个月"},  // 时间估算
            "cost_estimate": "律师费：5000-20000元，诉讼费：按标的额收取"     // 费用估算
        })
        
        // 返回深度咨询回复
        return base_response

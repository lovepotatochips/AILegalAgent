# 导入Session类型，用于数据库会话
from sqlalchemy.orm import Session
# 导入合规审核相关的数据模型
from app.schemas.compliance import ComplianceCheckRequest, ComplianceCheckResponse
# 导入合规审核相关的数据库模型
from app.models.compliance import ComplianceCheck, ComplianceReport, ComplianceType, RiskLevel
# 导入datetime类型，用于时间处理
from datetime import datetime
# 导入re模块，用于正则表达式匹配
import re


# 合规审核服务类
# 提供合同、制度等内容的合规性检查功能
class ComplianceService:
    def __init__(self, db: Session):
        # 保存数据库会话，用于后续的数据库操作
        self.db = db

    # 检查内容合规性方法
    # @param request: 合规审核请求，包含审核类型、目标类型和内容
    # @param user_id: 用户ID，标识是谁发起的审核
    # @return: 返回合规审核的摘要信息
    async def check_compliance(self, request: ComplianceCheckRequest, user_id: int) -> ComplianceCheckResponse:
        # 分析内容，识别其中的风险点
        # _analyze_content方法会根据不同的审核类型使用不同的规则
        risks = self._analyze_content(request.content, request.check_type)
        
        # 创建合规审核记录
        # 保存审核的基本信息和风险统计
        check = ComplianceCheck(
            user_id=user_id,                           # 用户ID
            check_type=ComplianceType(request.check_type),  # 审核类型（合同、制度等）
            target_type=request.target_type,              # 目标类型
            target_name=request.target_name,                # 目标名称
            content=request.content,                        # 审核的原始内容
            risk_count=len(risks),                        # 风险总数
            high_risk_count=sum(1 for r in risks if r["level"] == RiskLevel.HIGH),      # 高风险数量
            medium_risk_count=sum(1 for r in risks if r["level"] == RiskLevel.MEDIUM),  # 中风险数量
            low_risk_count=sum(1 for r in risks if r["level"] == RiskLevel.LOW)           # 低风险数量
        )
        
        # 将审核记录添加到数据库
        self.db.add(check)
        # 提交事务，保存审核记录
        self.db.commit()
        # 刷新审核对象，获取数据库生成的ID
        self.db.refresh(check)
        
        # 遍历所有风险，创建详细的风险报告
        for risk in risks:
            report = ComplianceReport(
                check_id=check.id,                        # 关联到审核记录
                risk_level=risk["level"],                   # 风险等级
                risk_description=risk["description"],         # 风险描述
                risk_location=risk.get("location"),          # 风险位置（如段落、条款）
                suggestion=risk.get("suggestion"),          # 修改建议
                applicable_law=risk.get("law")             # 适用法律
            )
            # 将风险报告添加到数据库
            self.db.add(report)
        
        # 提交事务，保存所有风险报告
        self.db.commit()
        
        # 返回审核记录
        return check

    # 检查文件合规性方法
    # 用于检查上传的文件是否合规
    # @param file_path: 文件路径
    # @param check_type: 审核类型
    # @param user_id: 用户ID
    # @return: 返回审核结果字典
    async def check_file_compliance(self, file_path: str, check_type: str, user_id: int) -> dict:
        try:
            # 以UTF-8编码打开文件并读取内容
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        # 捕获文件读取异常
        except Exception as e:
            content = ""
        
        request = ComplianceCheckRequest(
            check_type=check_type,
            target_type="file",
            target_name=file_path,
            content=content
        )
        
        return await self.check_compliance(request, user_id)

    def _analyze_content(self, content: str, check_type: str) -> list:
        risks = []
        
        if check_type == "contract":
            risks.extend(self._check_contract_compliance(content))
        elif check_type == "policy":
            risks.extend(self._check_policy_compliance(content))
        elif check_type == "workplace":
            risks.extend(self._check_workplace_compliance(content))
        elif check_type == "behavior":
            risks.extend(self._check_behavior_compliance(content))
        
        return risks

    def _check_contract_compliance(self, content: str) -> list:
        risks = []
        
        if not re.search(r'甲方|乙方|委托方|受托方', content):
            risks.append({
                "level": RiskLevel.HIGH,
                "description": "合同缺少当事人信息",
                "location": "合同主体",
                "suggestion": "应明确合同双方的身份信息、联系方式等",
                "law": "《民法典》第四百九十条"
            })
        
        if "违约责任" not in content and "违约" not in content:
            risks.append({
                "level": RiskLevel.HIGH,
                "description": "合同缺少违约责任条款",
                "location": "违约责任",
                "suggestion": "应明确约定违约责任，包括违约金、赔偿方式等",
                "law": "《民法典》第五百七十七条"
            })
        
        if "争议解决" not in content and "仲裁" not in content and "诉讼" not in content:
            risks.append({
                "level": RiskLevel.MEDIUM,
                "description": "合同缺少争议解决条款",
                "location": "争议解决",
                "suggestion": "应约定争议解决方式，如仲裁或诉讼",
                "law": "《民事诉讼法》第三十四条"
            })
        
        if "解除" not in content and "终止" not in content:
            risks.append({
                "level": RiskLevel.MEDIUM,
                "description": "合同缺少解除终止条款",
                "location": "解除终止",
                "suggestion": "应明确约定合同解除或终止的条件和程序",
                "law": "《民法典》第五百六十二条"
            })
        
        return risks

    def _check_policy_compliance(self, content: str) -> list:
        risks = []
        
        if "工资" in content and "最低工资" not in content:
            risks.append({
                "level": RiskLevel.HIGH,
                "description": "薪酬制度未明确最低工资标准",
                "location": "薪酬条款",
                "suggestion": "薪酬制度应符合当地最低工资标准",
                "law": "《最低工资规定》"
            })
        
        if "加班" in content and "加班费" not in content:
            risks.append({
                "level": RiskLevel.HIGH,
                "description": "加班制度未明确加班费标准",
                "location": "加班条款",
                "suggestion": "应明确加班费计算标准和支付方式",
                "law": "《劳动法》第四十四条"
            })
        
        if "社保" not in content and "社会保险" not in content:
            risks.append({
                "level": RiskLevel.HIGH,
                "description": "制度未涉及社会保险",
                "location": "社保条款",
                "suggestion": "应为员工缴纳社会保险",
                "law": "《社会保险法》"
            })
        
        return risks

    def _check_workplace_compliance(self, content: str) -> list:
        risks = []
        
        if "竞业限制" in content and "补偿金" not in content:
            risks.append({
                "level": RiskLevel.HIGH,
                "description": "竞业限制条款未约定补偿金",
                "location": "竞业限制",
                "suggestion": "竞业限制应约定经济补偿",
                "law": "《劳动合同法》第二十三条"
            })
        
        if "试用期" in content and re.search(r'试用期\s*[1-9]\s*年', content):
            risks.append({
                "level": RiskLevel.HIGH,
                "description": "试用期超过法定期限",
                "location": "试用期",
                "suggestion": "试用期应按合同期限确定，最长不超过6个月",
                "law": "《劳动合同法》第十九条"
            })
        
        return risks

    def _check_behavior_compliance(self, content: str) -> list:
        risks = []
        
        if "辞职" in content or "离职" in content:
            if "提前通知" not in content and "三十天" not in content:
                risks.append({
                    "level": RiskLevel.MEDIUM,
                    "description": "离职流程未明确通知期限",
                    "location": "离职通知",
                    "suggestion": "劳动者辞职应提前30日书面通知用人单位",
                    "law": "《劳动合同法》第三十七条"
                })
        
        return risks

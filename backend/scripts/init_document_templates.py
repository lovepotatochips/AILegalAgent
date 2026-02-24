import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine
from app.models.document import DocumentTemplate

def init_templates():
    db = SessionLocal()
    
    templates = [
        {
            "name": "借款合同",
            "category": "合同",
            "subcategory": "借贷",
            "description": "用于个人或机构之间的借款行为，明确借款金额、利息、还款方式等条款",
            "template_content": """借款合同

出借人（甲方）：{lender_name}
身份证号：{lender_id}
联系电话：{lender_phone}

借款人（乙方）：{borrower_name}
身份证号：{borrower_id}
联系电话：{borrower_phone}

为明确甲、乙双方的借贷关系，经双方协商一致，签订本合同：

第一条 借款金额
甲方向乙方提供借款人民币{amount}元（大写：{amount_chinese}）。

第二条 借款用途
乙方承诺将借款用于{purpose}，不得挪作他用。

第三条 借款期限
借款期限为{period}个月，自{start_date}起至{end_date}止。

第四条 利息及还款方式
1. 借款利息按年利率{interest_rate}%计算
2. 还款方式：{repayment_method}
3. 还款日期：{repayment_date}

第五条 违约责任
1. 乙方未按期还款的，应按逾期金额的{penalty_rate}%支付违约金
2. 乙方逾期还款超过{overdue_days}天的，甲方有权要求提前还款

第六条 其他约定
{other_terms}

第七条 争议解决
本合同争议由双方协商解决，协商不成的，可向甲方所在地人民法院起诉。

第八条 本合同一式两份，甲乙双方各执一份，具有同等法律效力。

甲方（签字）：__________________    乙方（签字）：__________________
日期：{sign_date}              日期：{sign_date}""",
            "fields": "lender_name,lender_id,lender_phone,borrower_name,borrower_id,borrower_phone,amount,amount_chinese,purpose,period,start_date,end_date,interest_rate,repayment_method,repayment_date,penalty_rate,overdue_days,other_terms,sign_date"
        },
        {
            "name": "劳动合同",
            "category": "合同",
            "subcategory": "劳动",
            "description": "用人单位与劳动者之间建立劳动关系的法律文件",
            "template_content": """劳动合同

甲方（用人单位）：{company_name}
法定代表人：{legal_representative}
地址：{company_address}
联系电话：{company_phone}

乙方（劳动者）：{employee_name}
身份证号：{employee_id}
住址：{employee_address}
联系电话：{employee_phone}

根据《中华人民共和国劳动法》等法律法规，甲乙双方经平等协商，签订本合同：

第一条 合同期限
本合同为{contract_type}合同，期限自{start_date}起至{end_date}止。

第二条 工作内容
乙方同意在{department}担任{position}岗位工作。

第三条 工作时间
实行{work_hours}工作制，每日工作{hours_per_day}小时，每周工作{days_per_week}天。

第四条 劳动报酬
1. 乙方月工资为{salary}元（税前）
2. 工资发放日期为每月{payday}日

第五条 社会保险
甲方按照国家和地方规定为乙方缴纳社会保险。

第六条 劳动保护和劳动条件
甲方为乙方提供符合国家规定的劳动条件和必要的劳动保护用品。

第七条 劳动纪律
乙方应遵守甲方的规章制度和劳动纪律。

第八条 合同的解除和终止
{termination_terms}

第九条 违约责任
{breach_terms}

第十条 争议解决
本合同争议由双方协商解决，协商不成的，可向劳动争议仲裁委员会申请仲裁。

第十一条 其他约定
{other_terms}

甲方（盖章）：__________________    乙方（签字）：__________________
日期：{sign_date}              日期：{sign_date}""",
            "fields": "company_name,legal_representative,company_address,company_phone,employee_name,employee_id,employee_address,employee_phone,contract_type,start_date,end_date,department,position,work_hours,hours_per_day,days_per_week,salary,payday,termination_terms,breach_terms,other_terms,sign_date"
        },
        {
            "name": "房屋租赁合同",
            "category": "合同",
            "subcategory": "房产",
            "description": "房屋租赁双方明确租赁关系、租金、期限等权利义务的合同",
            "template_content": """房屋租赁合同

出租方（甲方）：{landlord_name}
身份证号：{landlord_id}
联系电话：{landlord_phone}

承租方（乙方）：{tenant_name}
身份证号：{tenant_id}
联系电话：{tenant_phone}

根据《中华人民共和国民法典》等法律法规，甲乙双方经协商一致，签订本合同：

第一条 房屋基本情况
甲方将位于{property_address}的房屋出租给乙方使用，建筑面积{area}平方米。

第二条 租赁用途
乙方租赁该房屋用于{usage}，不得擅自改变房屋用途。

第三条 租赁期限
租赁期限自{start_date}起至{end_date}止，共计{total_months}个月。

第四条 租金及支付方式
1. 月租金为{monthly_rent}元（大写：{monthly_rent_chinese}）
2. 支付方式：{payment_method}
3. 押金为{deposit}元

第五条 其他费用
{expenses_terms}

第六条 房屋维护
1. 甲方负责房屋主体结构的维修
2. 乙方负责日常维护和合理使用
3. {maintenance_terms}

第七条 合同解除
{termination_terms}

第八条 违约责任
{breach_terms}

第九条 争议解决
本合同争议由双方协商解决，协商不成的，可向房屋所在地人民法院起诉。

第十条 其他约定
{other_terms}

甲方（签字）：__________________    乙方（签字）：__________________
日期：{sign_date}              日期：{sign_date}""",
            "fields": "landlord_name,landlord_id,landlord_phone,tenant_name,tenant_id,tenant_phone,property_address,area,usage,start_date,end_date,total_months,monthly_rent,monthly_rent_chinese,payment_method,deposit,expenses_terms,maintenance_terms,termination_terms,breach_terms,other_terms,sign_date"
        },
        {
            "name": "离婚协议书",
            "category": "家庭",
            "subcategory": "婚姻",
            "description": "夫妻双方协议离婚时，对子女抚养、财产分割等问题达成一致的协议",
            "template_content": """离婚协议书

甲方（男方）：{husband_name}
身份证号：{husband_id}
住址：{husband_address}

乙方（女方）：{wife_name}
身份证号：{wife_id}
住址：{wife_address}

甲乙双方于{marriage_date}在{marriage_place}登记结婚，现因{divorce_reason}，经双方协商一致，自愿离婚，达成如下协议：

第一条 离婚意愿
双方自愿离婚，同意到婚姻登记机关办理离婚登记。

第二条 子女抚养
{child_custody_terms}

第三条 财产分割
1. 房产：{property_division}
2. 存款：{savings_division}
3. 车辆：{vehicle_division}
4. 其他财产：{other_assets_division}

第四条 债务处理
{debt_terms}

第五条 其他约定
{other_terms}

第六条 本协议一式三份，甲乙双方各执一份，婚姻登记机关存档一份，自双方签字并经婚姻登记机关确认后生效。

甲方（签字）：__________________    乙方（签字）：__________________
日期：{sign_date}              日期：{sign_date}""",
            "fields": "husband_name,husband_id,husband_address,wife_name,wife_id,wife_address,marriage_date,marriage_place,divorce_reason,child_custody_terms,property_division,savings_division,vehicle_division,other_assets_division,debt_terms,other_terms,sign_date"
        },
        {
            "name": "授权委托书",
            "category": "通用",
            "subcategory": "委托",
            "description": "委托他人代为办理相关事务的法律文件",
            "template_content": """授权委托书

委托人：{principal_name}
身份证号：{principal_id}
联系电话：{principal_phone}

受托人：{agent_name}
身份证号：{agent_id}
联系电话：{agent_phone}

现委托{agent_name}作为我的代理人，全权处理以下事项：

委托事项：
{matters}

委托权限：
1. 代为提交、签收相关法律文书
2. 代为陈述事实和理由
3. 代为承认、变更、放弃诉讼请求
4. 代为进行和解、调解
5. 代为签署相关文件
6. 代为办理{specific_authority}

委托期限：
自{start_date}起至{end_date}止。

委托人承诺：受托人在委托权限内所实施的法律行为，委托人均予以认可并承担相应的法律后果。

委托人（签字）：__________________
日期：{sign_date}

受托人（签字）：__________________
日期：{sign_date}""",
            "fields": "principal_name,principal_id,principal_phone,agent_name,agent_id,agent_phone,matters,specific_authority,start_date,end_date,sign_date"
        }
    ]
    
    try:
        for template_data in templates:
            existing = db.query(DocumentTemplate).filter(
                DocumentTemplate.name == template_data["name"]
            ).first()
            
            if not existing:
                template = DocumentTemplate(**template_data)
                db.add(template)
                print(f"已添加模板：{template_data['name']}")
            else:
                print(f"模板已存在：{template_data['name']}")
        
        db.commit()
        print("\n文档模板初始化完成！")
        
    except Exception as e:
        db.rollback()
        print(f"初始化失败：{e}")
    finally:
        db.close()

if __name__ == "__main__":
    init_templates()

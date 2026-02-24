import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.core.database import SessionLocal
from app.models.law import LawArticle, LawType, LegalKnowledge


def init_sample_laws():
    db = SessionLocal()
    
    try:
        existing_laws = db.query(LawArticle).count()
        if existing_laws > 0:
            print(f"数据库中已有 {existing_laws} 条法律数据，跳过初始化")
            return
        
        sample_laws = [
            LawArticle(
                law_name="中华人民共和国刑法",
                law_type=LawType.CRIMINAL,
                article_number="第十七条",
                title="已满十六周岁的人犯罪",
                content="已满十六周岁的人犯罪，应当负刑事责任。已满十四周岁不满十六周岁的人，犯故意杀人、故意伤害致人重伤或者死亡、强奸、抢劫、贩卖毒品、放火、爆炸、投放危险物质罪的，应当负刑事责任。",
                interpretation="本条规定了刑事责任年龄。一般情况下，已满16周岁的人犯罪应当负刑事责任；已满14周岁不满16周岁的人，仅对特定的8种严重犯罪负刑事责任。",
                tags="刑事责任,年龄,犯罪"
            ),
            LawArticle(
                law_name="中华人民共和国民法典",
                law_type=LawType.CIVIL,
                article_number="第四百六十四条",
                title="借款合同定义",
                content="借款合同是借款人向贷款人借款，到期返还借款并支付利息的合同。",
                interpretation="借款合同是实践中最常见的合同类型之一，包括自然人之间的借款合同和金融机构与自然人、法人之间的借款合同。",
                tags="借款合同,金融,合同"
            ),
            LawArticle(
                law_name="中华人民共和国劳动合同法",
                law_type=LawType.LABOR,
                article_number="第十条",
                title="书面劳动合同",
                content="建立劳动关系，应当订立书面劳动合同。已建立劳动关系，未同时订立书面劳动合同的，应当自用工之日起一个月内订立书面劳动合同。",
                interpretation="用人单位与劳动者建立劳动关系必须订立书面劳动合同，最迟应在用工之日起一个月内订立。",
                tags="劳动合同,劳动关系,书面"
            ),
            LawArticle(
                law_name="中华人民共和国民法典",
                law_type=LawType.CIVIL,
                article_number="第一千零六十二条",
                title="夫妻财产",
                content="夫妻在婚姻关系存续期间所得的下列财产，为夫妻的共同财产，归夫妻共同所有：（一）工资、奖金、劳务报酬；（二）生产、经营、投资的收益；（三）知识产权的收益；（四）继承或者受赠的财产，但是本法第一千零六十三条第三项规定的除外；（五）其他应当归共同所有的财产。",
                interpretation="本条明确了夫妻共同财产的范围，包括工资奖金、经营收益、知识产权收益、继承受赠财产等。",
                tags="夫妻财产,婚姻,共同财产"
            ),
            LawArticle(
                law_name="中华人民共和国公司法",
                law_type=LawType.COMMERCIAL,
                article_number="第三条",
                title="公司定义",
                content="公司是企业法人，有独立的法人财产，享有法人财产权。公司以其全部财产对公司的债务承担责任。有限责任公司的股东以其认缴的出资额为限对公司承担责任；股份有限公司的股东以其认购的股份为限对公司承担责任。",
                interpretation="公司是独立法人，以其全部财产承担责任。股东仅以其出资额或认购股份为限承担有限责任。",
                tags="公司,法人,责任"
            )
        ]
        
        for law in sample_laws:
            db.add(law)
        
        db.commit()
        print(f"已添加 {len(sample_laws)} 条法律条款示例")
        
        sample_knowledge = [
            LegalKnowledge(
                category="法律常识",
                title="什么是诉讼时效",
                content="诉讼时效是指权利人向人民法院请求保护其民事权利的法定期间。在诉讼时效期间内，权利人向人民法院提起诉讼的，人民法院应当受理；诉讼时效期间届满后，权利人向人民法院提起诉讼的，人民法院不予保护。",
                question="诉讼时效是什么意思？",
                answer="诉讼时效是指权利人向人民法院请求保护其民事权利的法定期间。普通诉讼时效期间为三年，自权利人知道或者应当知道权利受到损害以及义务人之日起计算。",
                tags="诉讼时效,民事诉讼,期间"
            ),
            LegalKnowledge(
                category="法律常识",
                title="合同解除的法定条件",
                content="有下列情形之一的，当事人可以解除合同：（一）因不可抗力致使不能实现合同目的；（二）在履行期限届满前，当事人一方明确表示或者以自己的行为表明不履行主要债务；（三）当事人一方迟延履行主要债务，经催告后在合理期限内仍未履行；（四）当事人一方迟延履行债务或者有其他违约行为致使不能实现合同目的。",
                question="什么情况下可以解除合同？",
                answer="根据民法典规定，出现不可抗力、预期违约、迟延履行经催告后仍未履行、根本违约等情形时，当事人可以解除合同。",
                tags="合同解除,违约,民法典"
            )
        ]
        
        for knowledge in sample_knowledge:
            db.add(knowledge)
        
        db.commit()
        print(f"已添加 {len(sample_knowledge)} 条法律知识示例")
        
    except Exception as e:
        print(f"初始化失败: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    print("开始初始化示例法律数据...")
    init_sample_laws()
    print("初始化完成！")

# 导入类型提示：List列表、Dict字典、Optional可选
from typing import List, Dict, Optional
# 导入Session类型，用于数据库会话
from sqlalchemy.orm import Session
# 导入法律知识相关的数据模型
from app.models.law import LawArticle, LegalCase, LegalKnowledge
# 导入向量数据库实例
from app.core.vector_db import vector_db
# 导入logging日志模块
import logging

# 创建日志记录器
logger = logging.getLogger(__name__)
# 设置日志级别为DEBUG，记录所有级别的日志
logger.setLevel(logging.DEBUG)
# 创建控制台处理器，输出到终端
handler = logging.StreamHandler()
handler.setLevel(logging.DEBUG)
# 设置日志格式：时间-名称-级别-消息
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
# 将处理器添加到日志记录器
logger.addHandler(handler)


# 知识服务类
# 负责法律知识的索引管理和检索
class KnowledgeService:
    def __init__(self, db: Session):
        # 保存数据库会话，用于后续的数据库操作
        self.db = db
        # 定义法律条文的向量集合名称
        self.law_collection = "legal_laws"
        # 定义法律案例的向量集合名称
        self.case_collection = "legal_cases"
        # 定义法律知识的向量集合名称
        self.knowledge_collection = "legal_knowledge"
    
    # 索引所有法律条文方法
    # 将数据库中的所有法律条文索引到向量数据库
    # @return: 返回索引的法律条文数量
    def index_all_laws(self) -> int:
        try:
            // 查询数据库中的所有法律条文
            laws = self.db.query(LawArticle).all()
            
            // 准备索引数据
            documents = []      // 文档内容列表
            metadatas = []      // 元数据列表
            ids = []             // 文档ID列表
            
            // 遍历每个法律条文
            for law in laws:
                // 拼接法律条文的关键信息作为文档文本
                doc_text = f"{law.law_name} {law.article_number} {law.title or ''} {law.content}"
                documents.append(doc_text)
                // 添加法律条文的元数据
                metadatas.append({
                    "id": law.id,                    // 法律条文ID
                    "law_name": law.law_name,          // 法律名称
                    "law_type": law.law_type.value,    // 法律类型
                    "article_number": law.article_number, // 条文编号
                    "title": law.title or ""             // 条文标题
                })
                // 生成唯一的文档ID
                ids.append(f"law_{law.id}")
            
            // 如果有法律条文，则进行索引
            if documents:
                try:
                    // 删除旧的向量集合
                    vector_db.delete_collection(self.law_collection)
                except:
                    // 如果集合不存在，忽略错误
                    pass
                // 将文档添加到向量数据库
                vector_db.add_documents(self.law_collection, documents, metadatas, ids)
                // 记录日志
                logger.info(f"Indexed {len(documents)} law articles")
            
            // 返回索引的法律条文数量
            return len(documents)
        // 捕获异常
        except Exception as e:
            // 记录错误日志
            logger.error(f"Failed to index laws: {e}")
            // 重新抛出异常
            raise
    
    // 索引所有法律案例方法
    // 将数据库中的所有法律案例索引到向量数据库
    // @return: 返回索引的案例数量
    def index_all_cases(self) -> int:
        try:
            // 查询数据库中的所有法律案例
            cases = self.db.query(LegalCase).all()
            
            // 准备索引数据
            documents = []      // 文档内容列表
            metadatas = []      // 元数据列表
            ids = []             // 文档ID列表
            
            // 遍历每个案例
            for case in cases:
                // 拼接案例的关键信息作为文档文本
                doc_text = f"{case.case_name} {case.case_summary} {case.key_points or ''}"
                documents.append(doc_text)
                // 添加案例的元数据
                metadatas.append({
                    "id": case.id,                    // 案例ID
                    "case_name": case.case_name,          // 案例名称
                    "case_type": case.case_type,         // 案例类型
                    "court_name": case.court_name or "",  // 法院名称
                    "region": case.region or ""           // 地区
                })
                // 生成唯一的文档ID
                ids.append(f"case_{case.id}")
            
            // 如果有案例，则进行索引
            if documents:
                try:
                    // 删除旧的向量集合
                    vector_db.delete_collection(self.case_collection)
                except:
                    // 如果集合不存在，忽略错误
                    pass
                // 将文档添加到向量数据库
                vector_db.add_documents(self.case_collection, documents, metadatas, ids)
                // 记录日志
                logger.info(f"Indexed {len(documents)} legal cases")
            
            // 返回索引的案例数量
            return len(documents)
        // 捕获异常
        except Exception as e:
            // 记录错误日志
            logger.error(f"Failed to index cases: {e}")
            // 重新抛出异常
            raise
    
    // 索引所有法律知识方法
    // 将数据库中的所有法律知识索引到向量数据库
    // @return: 返回索引的知识条目数量
    def index_all_knowledge(self) -> int:
        try:
            // 查询数据库中的所有法律知识
            knowledge_items = self.db.query(LegalKnowledge).all()
            
            // 准备索引数据
            documents = []      // 文档内容列表
            metadatas = []      // 元数据列表
            ids = []             // 文档ID列表
            
            // 遍历每个知识条目
            for item in knowledge_items:
                // 拼接知识条目的关键信息作为文档文本
                doc_text = f"{item.title} {item.content} {item.answer or ''}"
                documents.append(doc_text)
                // 添加知识条目的元数据
                metadatas.append({
                    "id": item.id,            // 知识条目ID
                    "category": item.category,  // 分类
                    "title": item.title         // 标题
                })
                // 生成唯一的文档ID
                ids.append(f"knowledge_{item.id}")
            
            // 如果有知识条目，则进行索引
            if documents:
                try:
                    // 删除旧的向量集合
                    vector_db.delete_collection(self.knowledge_collection)
                except:
                    // 如果集合不存在，忽略错误
                    pass
                // 将文档添加到向量数据库
                vector_db.add_documents(self.knowledge_collection, documents, metadatas, ids)
                // 记录日志
                logger.info(f"Indexed {len(documents)} knowledge items")
            
            // 返回索引的知识条目数量
            return len(documents)
        // 捕获异常
        except Exception as e:
            // 记录错误日志
            logger.error(f"Failed to index knowledge: {e}")
            // 重新抛出异常
            raise
    
    // 搜索法律条文方法
    // 根据查询词在向量数据库中搜索相关法律条文
    // @param query: 查询词
    // @param n_results: 返回结果数量，默认为5
    // @return: 返回法律条文列表
    def search_laws(self, query: str, n_results: int = 5) -> List[Dict]:
        try:
            // 打印调试信息
            print(f"[DEBUG] Searching laws for query: {query}")
            // 记录日志
            logger.info(f"Searching laws for query: {query}")
            // 在向量数据库中查询
            results = vector_db.query(self.law_collection, query, n_results)
            // 打印查询结果
            print(f"[DEBUG] Query results: {results}")
            // 记录查询结果
            logger.info(f"Query results: {results}")
            // 获取文档列表
            docs = results.get('documents', [[]])[0]
            // 打印文档数量
            print(f"[DEBUG] Documents count: {len(docs)}")
            // 记录文档数量
            logger.info(f"Documents count: {len(docs)}")
            
            // 如果没有查询结果，返回空列表
            if not results or not results.get("documents"):
                return []
            
            // 获取查询结果
            documents = results["documents"][0]
            metadatas = results["metadatas"][0]
            distances = results["distances"][0]
            
            // 准备搜索结果列表
            search_results = []
            // 遍历查询结果
            for doc, meta, dist in zip(documents, metadatas, distances):
                // 获取法律条文ID
                law_id = meta["id"]
                // 从数据库查询完整的法律条文
                law = self.db.query(LawArticle).filter(LawArticle.id == law_id).first()
                
                // 如果法律条文存在，添加到结果列表
                if law:
                    search_results.append({
                        "id": law.id,                    // 法律条文ID
                        "law_name": law.law_name,          // 法律名称
                        "article_number": law.article_number, // 条文编号
                        "title": law.title,                // 条文标题
                        "content": law.content,            // 条文内容
                        "interpretation": law.interpretation, // 条文解读
                        "score": 1 - dist                // 相关性得分（距离越小，得分越高）
                    })
            
            // 返回搜索结果
            return search_results
        // 捕获异常
        except Exception as e:
            // 记录错误日志
            logger.error(f"Failed to search laws: {e}")
            // 返回空列表
            return []
    
    // 搜索法律案例方法
    // 根据查询词在向量数据库中搜索相关法律案例
    // @param query: 查询词
    // @param n_results: 返回结果数量，默认为5
    // @return: 返回法律案例列表
    def search_cases(self, query: str, n_results: int = 5) -> List[Dict]:
        try:
            // 在向量数据库中查询
            results = vector_db.query(self.case_collection, query, n_results)
            
            // 如果没有查询结果，返回空列表
            if not results or not results.get("documents"):
                return []
            
            // 获取查询结果
            documents = results["documents"][0]
            metadatas = results["metadatas"][0]
            distances = results["distances"][0]
            
            // 准备搜索结果列表
            search_results = []
            // 遍历查询结果
            for doc, meta, dist in zip(documents, metadatas, distances):
                // 获取案例ID
                case_id = meta["id"]
                // 从数据库查询完整的案例
                case = self.db.query(LegalCase).filter(LegalCase.id == case_id).first()
                
                // 如果案例存在，添加到结果列表
                if case:
                    search_results.append({
                        "id": case.id,                    // 案例ID
                        "case_name": case.case_name,          // 案例名称
                        "case_type": case.case_type,         // 案例类型
                        "court_name": case.court_name,      // 法院名称
                        "case_summary": case.case_summary,    // 案情摘要
                        "key_points": case.key_points,        // 关键点
                        "judgment_result": case.judgment_result, // 判决结果
                        "score": 1 - dist                 // 相关性得分
                    })
            
            // 返回搜索结果
            return search_results
        // 捕获异常
        except Exception as e:
            // 记录错误日志
            logger.error(f"Failed to search cases: {e}")
            // 返回空列表
            return []
    
    // 搜索法律知识方法
    // 根据查询词在向量数据库中搜索相关法律知识
    // @param query: 查询词
    // @param n_results: 返回结果数量，默认为5
    // @return: 返回法律知识列表
    def search_knowledge(self, query: str, n_results: int = 5) -> List[Dict]:
        try:
            // 在向量数据库中查询
            results = vector_db.query(self.knowledge_collection, query, n_results)
            
            // 如果没有查询结果，返回空列表
            if not results or not results.get("documents"):
                return []
            
            // 获取查询结果
            documents = results["documents"][0]
            metadatas = results["metadatas"][0]
            distances = results["distances"][0]
            
            // 准备搜索结果列表
            search_results = []
            // 遍历查询结果
            for doc, meta, dist in zip(documents, metadatas, distances):
                // 获取知识条目ID
                knowledge_id = meta["id"]
                // 从数据库查询完整的知识条目
                knowledge = self.db.query(LegalKnowledge).filter(LegalKnowledge.id == knowledge_id).first()
                
                // 如果知识条目存在，添加到结果列表
                if knowledge:
                    search_results.append({
                        "id": knowledge.id,               // 知识条目ID
                        "category": knowledge.category,      // 分类
                        "title": knowledge.title,          // 标题
                        "content": knowledge.content,        // 内容
                        "question": knowledge.question,      // 问题
                        "answer": knowledge.answer,          // 答案
                        "score": 1 - dist               // 相关性得分
                    })
            
            // 返回搜索结果
            return search_results
        // 捕获异常
        except Exception as e:
            // 记录错误日志
            logger.error(f"Failed to search knowledge: {e}")
            // 返回空列表
            return []
    
    // 综合搜索方法
    // 在所有集合中搜索相关内容
    // @param query: 查询词
    // @param n_results: 每个集合返回的结果数量，默认为5
    // @return: 返回包含法条、案例、知识的字典
    def search_all(self, query: str, n_results: int = 5) -> Dict[str, List[Dict]]:
        return {
            "laws": self.search_laws(query, n_results),       // 搜索法律条文
            "cases": self.search_cases(query, n_results),      // 搜索法律案例
            "knowledge": self.search_knowledge(query, n_results)  // 搜索法律知识
        }

# 导入类型提示：List列表、Dict字典、Optional可选
from typing import List, Dict, Optional
# 导入Session类型，用于数据库会话
from sqlalchemy.orm import Session
# 导入知识服务，用于查询法律知识
from app.services.knowledge_service import KnowledgeService
# 导入OpenAI客户端，用于调用大语言模型
from openai import OpenAI
# 导入应用配置
from app.core.config import settings
# 导入logging日志模块
import logging

# 创建日志记录器
# 用于记录RAG服务的运行信息和错误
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


# RAG服务类
# RAG：Retrieval-Augmented Generation，检索增强生成
# 结合向量检索和大语言模型，为用户提供准确的法律咨询服务
class RAGService:
    def __init__(self, db: Session):
        # 保存数据库会话，用于后续的数据库操作
        self.db = db
        # 初始化知识服务，用于查询法律知识
        self.knowledge_service = KnowledgeService(db)
        
        # 如果配置了AI API密钥，则创建OpenAI客户端
        if settings.AI_API_KEY:
            self.client = OpenAI(
                api_key=settings.AI_API_KEY,        # API密钥
                base_url=settings.AI_API_BASE       # API基础URL
            )
        else:
            # 未配置API密钥，使用降级方案（仅基于知识库）
            self.client = None
            # 记录警告日志
            logger.warning("AI API key not configured, using fallback responses")
    
    # 分析用户意图方法
    # 根据用户消息的关键词，判断用户想要做什么
    # @param message: 用户的消息内容
    # @return: 返回意图类型字符串
    def analyze_intent(self, message: str) -> str:
        # 将消息转为小写，便于匹配
        message_lower = message.lower()
        
        # 检查是否为法律条文查询意图
        # 匹配关键词：法条、法律、查询、法规、规定、责任、年龄、刑事、民事、劳动、合同等
        if any(keyword in message_lower for keyword in ["法条", "法律", "查询", "法规", "规定", "责任", "年龄", "刑事", "民事", "劳动", "合同", "刑法", "民法", "劳动法"]):
            return "law_query"
        # 检查是否为案例查询意图
        # 匹配关键词：案例、判决、判例、判决书
        elif any(keyword in message_lower for keyword in ["案例", "判决", "判例", "判决书"]):
            return "case_query"
        # 检查是否为法律咨询意图
        # 匹配关键词：咨询、问、怎么办、如何、建议
        elif any(keyword in message_lower for keyword in ["咨询", "问", "怎么办", "如何", "建议"]):
            return "consultation"
        # 检查是否为文书请求意图
        # 匹配关键词：文书、合同、协议、模板、借条
        elif any(keyword in message_lower for keyword in ["文书", "合同", "协议", "模板", "借条"]):
            return "document"
        # 检查是否为合规审核意图
        # 匹配关键词：审核、合规、风险、审查
        elif any(keyword in message_lower for keyword in ["审核", "合规", "风险", "审查"]):
            return "compliance"
        # 其他情况为通用查询
        else:
            return "general"
    
    # 生成响应方法
    # 根据用户消息和上下文，使用RAG技术生成响应
    # @param message: 用户的消息内容
    # @param context: 可选的上下文信息
    # @return: 返回包含响应内容和元数据的字典
    async def generate_response(self, message: str, context: Optional[str] = None) -> Dict:
        # 打印调试信息
        print(f"[RAG] Generating response for message: {message}")
        # 记录日志
        logger.info(f"Generating response for message: {message}")
        # 分析用户意图
        intent = self.analyze_intent(message)
        # 打印检测到的意图
        print(f"[RAG] Detected intent: {intent}")
        # 记录意图到日志
        logger.info(f"Detected intent: {intent}")
        
        try:
            # 根据不同的意图，调用不同的处理方法
            if intent == "law_query":
                # 处理法律条文查询
                return await self._handle_law_query(message)
            elif intent == "case_query":
                # 处理案例查询
                return await self._handle_case_query(message)
            elif intent == "consultation":
                # 处理法律咨询
                return await self._handle_consultation(message)
            elif intent == "document":
                # 处理文书请求
                return await self._handle_document_request(message)
            elif intent == "compliance":
                # 处理合规审核请求
                return await self._handle_compliance_request(message)
            else:
                # 处理通用查询
                return await self._handle_general_query(message)
        # 捕获处理过程中的异常
        except Exception as e:
            # 记录错误日志
            logger.error(f"Error generating response: {e}")
            # 返回错误响应
            return {
                "content": self._get_error_response(),
                "metadata": {"intent": intent, "error": str(e)}
            }
    
    # 处理法律条文查询的方法
    # @param message: 用户的查询消息
    # @return: 返回包含法条信息和元数据的字典
    async def _handle_law_query(self, message: str) -> Dict:
        # 记录正在处理的查询
        logger.info(f"Handling law query: {message}")
        # 从知识库中搜索相关法律条文，最多返回3条
        search_results = self.knowledge_service.search_laws(message, n_results=3)
        # 记录搜索结果数量
        logger.info(f"Law search returned {len(search_results)} results")
        
        # 如果没有找到相关法条
        if not search_results:
            return {
                # 返回友好的提示信息
                "content": f"抱歉，我在知识库中没有找到关于\"{message}\"的相关法条。\n\n您可以尝试：\n1. 使用更具体的法律名称或法条编号\n2. 描述具体的法律问题\n3. 提供相关的法律领域（如民事、刑事、劳动等）",
                # 标记为未找到结果
                "metadata": {"intent": "law_query", "found": False}
            }
        
        # 格式化法条搜索结果，便于展示
        relevant_laws = self._format_law_results(search_results)
        
        # 如果配置了AI客户端，使用LLM生成更智能的回答
        if self.client:
            # 调用LLM，传入用户消息和法条上下文
            response = await self._call_llm_with_context(
                message,
                relevant_laws,
                "法律法条查询"
            )
            return {
                # 返回LLM生成的回答
                "content": response,
                # 标记为已找到结果，并包含法条ID
                "metadata": {"intent": "law_query", "found": True, "sources": [r["id"] for r in search_results]}
            }
        else:
            # 没有配置AI客户端，使用降级方案
            return {
                # 直接返回格式化的法条结果
                "content": f"根据知识库查询，以下是与\"{message}\"相关的法条：\n\n{relevant_laws}\n\n【温馨提示】以上内容仅供参考，具体法律问题请咨询专业律师。",
                # 标记为已找到结果，并包含法条ID
                "metadata": {"intent": "law_query", "found": True, "sources": [r["id"] for r in search_results]}
            }
    
    # 处理案例查询的方法
    # @param message: 用户的查询消息
    # @return: 返回包含案例信息和元数据的字典
    async def _handle_case_query(self, message: str) -> Dict:
        # 从知识库中搜索相关案例，最多返回3条
        search_results = self.knowledge_service.search_cases(message, n_results=3)
        
        # 如果没有找到相关案例
        if not search_results:
            return {
                # 返回友好的提示信息
                "content": f"抱歉，我在知识库中没有找到关于\"{message}\"的相关案例。\n\n您可以尝试：\n1. 提供更具体的案件类型或关键词\n2. 提及相关的法院或地区\n3. 描述案件的主要争议点",
                # 标记为未找到结果
                "metadata": {"intent": "case_query", "found": False}
            }
        
        # 格式化案例搜索结果
        relevant_cases = self._format_case_results(search_results)
        
        # 如果配置了AI客户端，使用LLM生成更智能的回答
        if self.client:
            response = await self._call_llm_with_context(
                message,
                relevant_cases,
                "法律案例查询"
            )
            return {
                # 返回LLM生成的回答
                "content": response,
                # 标记为已找到结果，并包含案例ID
                "metadata": {"intent": "case_query", "found": True, "sources": [r["id"] for r in search_results]}
            }
        else:
            # 没有配置AI客户端，使用降级方案
            return {
                # 直接返回格式化的案例结果
                "content": f"根据知识库查询，以下是与\"{message}\"相关的案例：\n\n{relevant_cases}\n\n【温馨提示】案例仅供参考，具体案件处理请咨询专业律师。",
                # 标记为已找到结果，并包含案例ID
                "metadata": {"intent": "case_query", "found": True, "sources": [r["id"] for r in search_results]}
            }
    
    # 处理法律咨询的方法
    # @param message: 用户的咨询问题
    # @return: 返回包含咨询建议和元数据的字典
    async def _handle_consultation(self, message: str) -> Dict:
        # 从知识库中搜索所有相关内容，最多返回2条
        search_results = self.knowledge_service.search_all(message, n_results=2)
        
        # 格式化搜索结果
        relevant_context = self._format_search_results(search_results)
        
        # 如果配置了AI客户端，使用LLM生成更智能的回答
        if self.client:
            response = await self._call_llm_with_context(
                message,
                relevant_context,
                "法律咨询"
            )
            return {
                # 返回LLM生成的回答
                "content": response,
                # 标记意图为咨询
                "metadata": {"intent": "consultation"}
            }
        else:
            # 没有配置AI客户端，使用降级方案
            return {
                # 返回基于知识库的咨询建议
                "content": f"收到您的咨询：{message}\n\n基于知识库的参考信息：\n{relevant_context}\n\n为了给您提供更准确的法律建议，请您补充以下信息：\n\n1. 事情发生的具体时间\n2. 涉及的相关方\n3. 已有的证据或材料\n4. 您希望达到的目标\n\n【温馨提示】本咨询建议仅供参考，不构成正式法律意见。复杂案件建议委托专业律师。",
                # 标记意图为咨询
                "metadata": {"intent": "consultation"}
            }
    
    # 处理文书请求的方法
    # @param message: 用户的请求消息
    # @return: 返回包含文书服务信息和元数据的字典
    async def _handle_document_request(self, message: str) -> Dict:
        # 从知识库中搜索相关知识，最多返回2条
        search_results = self.knowledge_service.search_knowledge(message, n_results=2)
        
        # 如果有搜索结果，构建参考信息
        if search_results:
            relevant_info = "\n".join([f"- {r['title']}: {r['content'][:100]}..." for r in search_results])
        else:
            # 没有搜索结果
            relevant_info = "暂无相关模板信息"
        
        return {
            # 返回文书服务说明
            "content": f"我理解您需要法律文书服务。我可以帮您：\n\n1. 生成标准法律文书（借条、合同、协议等）\n2. 优化您已写的文书\n3. 审核文书合规性\n\n参考信息：\n{relevant_info}\n\n请告诉我您需要哪种服务，以及具体的文书类型。",
            # 标记意图为文书
            "metadata": {"intent": "document"}
        }
    
    # 处理合规审核请求的方法
    # @param message: 用户的请求消息
    # @return: 返回包含合规服务信息和元数据的字典
    async def _handle_compliance_request(self, message: str) -> Dict:
        return {
            # 返回合规审核服务说明
            "content": "我可以帮您进行合规审核，支持以下类型：\n\n1. 合同合规审核\n2. 企业制度审核\n3. 职场合规审核\n4. 行业专属合规审核\n\n请上传您需要审核的文件，或直接粘贴内容，我将为您识别风险点。",
            # 标记意图为合规审核
            "metadata": {"intent": "compliance"}
        }
    
    # 处理通用查询的方法
    # @param message: 用户的查询消息
    # @return: 返回包含查询结果和元数据的字典
    async def _handle_general_query(self, message: str) -> Dict:
        # 从知识库中搜索相关知识，最多返回2条
        search_results = self.knowledge_service.search_knowledge(message, n_results=2)
        
        # 如果有搜索结果，构建参考信息
        if search_results:
            relevant_info = "\n\n".join([f"**{r['title']}**\n{r['content']}" for r in search_results])
        else:
            # 没有搜索结果
            relevant_info = ""
        
        # 如果配置了AI客户端，使用LLM生成更智能的回答
        if self.client:
            response = await self._call_llm_with_context(
                message,
                relevant_info,
                "通用查询"
            )
            return {
                # 返回LLM生成的回答
                "content": response,
                # 标记意图为通用查询
                "metadata": {"intent": "general"}
            }
        else:
            # 没有配置AI客户端，使用降级方案
            # 构建帮助文本
            help_text = """您好！我是AI法律助手，可以为您提供以下服务：

📚 法律知识查询 - 法条、案例、法律常识
💬 智能法律咨询 - 各类法律问题解答
📝 法律文书服务 - 生成、优化、审核文书
✅ 合规审核服务 - 识别法律风险
⚖️ 案件辅助工具 - 维权指引、证据收集
🔧 辅助工具 - 计算器、日历等

请告诉我您需要什么帮助，我会尽力为您提供专业的法律建议。

【温馨提示】本服务仅供参考，不构成正式法律意见。"""
            
            # 如果有参考信息，附加到帮助文本后面
            if relevant_info:
                return {
                    "content": f"{help_text}\n\n相关参考信息：\n{relevant_info}",
                    # 标记意图为通用查询
                    "metadata": {"intent": "general"}
                }
            else:
                return {
                    # 只返回帮助文本
                    "content": help_text,
                    # 标记意图为通用查询
                    "metadata": {"intent": "general"}
                }
    
    # 调用大语言模型（LLM）生成响应的方法
    # 将知识库内容作为上下文，让LLM生成更准确的回答
    # @param user_message: 用户的消息内容
    # @param context: 从知识库检索到的相关内容
    # @param task_type: 任务类型（如法律法条查询、法律咨询等）
    # @return: 返回LLM生成的回答字符串
    async def _call_llm_with_context(self, user_message: str, context: str, task_type: str) -> str:
        try:
            # 构建提示词（Prompt），包含任务类型、知识库内容和用户问题
            prompt = f"""你是一个专业的法律助手AI。请根据以下知识库内容回答用户的问题。

任务类型：{task_type}

知识库内容：
{context}

用户问题：
{user_message}

请基于知识库内容提供准确、专业的回答。如果知识库内容不足，请说明并提供一般性建议。回答要清晰、有条理，并注明【仅供参考】等提示。"""

            # 调用OpenAI的聊天完成API
            response = self.client.chat.completions.create(
                model=settings.AI_MODEL,  # 使用的模型名称
                messages=[
                    # 系统消息，设定AI的角色
                    {"role": "system", "content": "你是一个专业的法律助手，基于中国法律知识库为用户提供法律咨询服务。"},
                    # 用户消息，包含构建的提示词
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,      # 温度参数，控制回答的创造性（0-1之间，越高越有创造性）
                max_tokens=1500,      # 最大生成token数
                timeout=30.0          # 请求超时时间（秒）
            )
            
            # 返回生成的回答内容
            return response.choices[0].message.content
        # 捕获调用异常
        except Exception as e:
            # 记录错误日志
            logger.error(f"LLM call failed: {e}")
            # 使用降级方案，直接返回格式化的知识库内容
            return self._format_fallback_response(user_message, context)
    
    # 格式化法条搜索结果的方法
    # 将法条数据转换为易读的文本格式
    # @param results: 法条搜索结果列表
    # @return: 返回格式化后的字符串
    def _format_law_results(self, results: List[Dict]) -> str:
        # 创建空列表，用于存储格式化后的法条
        formatted = []
        # 遍历法条结果，使用enumerate获取索引
        for i, law in enumerate(results, 1):
            # 格式化单条法条，包含编号、法律名称、条文编号、标题、内容和解读
            formatted.append(f"""
{i}. **{law['law_name']}** {law['article_number']}
   标题：{law['title'] or '无标题'}
   内容：{law['content']}
   解读：{law['interpretation'] or '暂无解读'}
""")
        # 将所有格式化后的法条用换行符连接
        return "\n".join(formatted)
    
    # 格式化案例搜索结果的方法
    # 将案例数据转换为易读的文本格式
    # @param results: 案例搜索结果列表
    # @return: 返回格式化后的字符串
    def _format_case_results(self, results: List[Dict]) -> str:
        # 创建空列表，用于存储格式化后的案例
        formatted = []
        # 遍历案例结果，使用enumerate获取索引
        for i, case in enumerate(results, 1):
            # 格式化单个案例，包含编号、案件名称、类型、法院、摘要、关键点和判决结果
            formatted.append(f"""
{i}. **{case['case_name']}**
   案件类型：{case['case_type']}
   法院：{case['court_name'] or '未标注'}
   案情摘要：{case['case_summary']}
   关键点：{case['key_points'] or '暂无'}
   判决结果：{case['judgment_result'] or '未标注'}
""")
        # 将所有格式化后的案例用换行符连接
        return "\n".join(formatted)
    
    # 格式化综合搜索结果的方法
    # 将法条、案例、知识等搜索结果组合成易读的文本
    # @param results: 包含法条、案例、知识的字典
    # @return: 返回格式化后的字符串
    def _format_search_results(self, results: Dict[str, List[Dict]]) -> str:
        # 创建空列表，用于存储各部分的格式化内容
        parts = []
        
        # 如果有法条搜索结果，添加法条部分
        if results.get("laws"):
            parts.append("**相关法条：**\n" + self._format_law_results(results["laws"]))
        
        # 如果有案例搜索结果，添加案例部分
        if results.get("cases"):
            parts.append("**相关案例：**\n" + self._format_case_results(results["cases"]))
        
        # 如果有知识搜索结果，添加知识部分
        if results.get("knowledge"):
            parts.append("**相关知识：**\n" + "\n".join([f"- {r['title']}: {r['content'][:150]}..." for r in results["knowledge"]]))
        
        # 将所有部分用双换行符连接
        return "\n\n".join(parts)
    
    # 格式化降级响应的方法
    # 当LLM调用失败时，直接返回知识库内容
    # @param message: 用户的消息
    # @param context: 知识库内容
    # @return: 返回格式化后的响应字符串
    def _format_fallback_response(self, message: str, context: str) -> str:
        # 返回基于知识库的直接回答
        return f"""基于知识库，我为您找到以下相关信息：

{context}

【温馨提示】以上内容仅供参考，具体法律问题请咨询专业律师。"""
    
    # 获取错误响应的方法
    # 当处理请求发生错误时返回的错误消息
    # @return: 返回错误消息字符串
    def _get_error_response(self) -> str:
        return "抱歉，处理您的请求时遇到了问题。请稍后再试或尝试用其他方式描述您的问题。"

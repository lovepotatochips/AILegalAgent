# 导入ChromaDB向量数据库客户端
import chromadb
# 导入ChromaDB配置（虽然这里未直接使用）
from chromadb.config import Settings
# 导入类型提示
from typing import List, Dict, Optional
# 导入日志模块
import logging
# 导入操作系统相关模块
import os

# 配置日志系统，设置日志级别为INFO
logging.basicConfig(level=logging.INFO)
# 获取当前模块的日志记录器
logger = logging.getLogger(__name__)

# 构建向量数据库存储路径
# 从当前文件所在目录向上两级到达项目根目录，然后进入chroma_db文件夹
VECTOR_DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "chroma_db")
# 将相对路径转换为绝对路径
VECTOR_DB_PATH = os.path.abspath(VECTOR_DB_PATH)


# 向量数据库管理类
# 使用单例模式确保整个应用只有一个VectorDB实例
class VectorDB:
    # 类变量，存储单例实例
    _instance = None
    # 类变量，用于线程安全锁（简化版本）
    _lock = object()
    
    # 重写__new__方法实现单例模式
    # 单例模式确保无论创建多少次VectorDB对象，都返回同一个实例
    def __new__(cls):
        # 如果实例不存在，创建新实例
        if cls._instance is None:
            # 调用父类的__new__方法创建实例
            cls._instance = super().__new__(cls)
            # 标记实例未初始化
            cls._instance._initialized = False
        # 返回单例实例
        return cls._instance
    
    # 初始化方法
    # 创建ChromaDB客户端并初始化向量数据库
    def __init__(self):
        # 如果已经初始化过，直接返回
        if self._initialized:
            logger.info(f"Vector database already initialized at {VECTOR_DB_PATH}")
            return
        
        try:
            # 创建向量数据库存储目录，如果已存在则不报错
            os.makedirs(VECTOR_DB_PATH, exist_ok=True)
            # 创建ChromaDB持久化客户端
            # PersistentClient会将数据持久化存储到磁盘
            # path参数指定数据存储路径
            self.client = chromadb.PersistentClient(
                path=VECTOR_DB_PATH
            )
            # 标记已初始化
            self._initialized = True
            logger.info(f"Vector database initialized successfully at {VECTOR_DB_PATH}")
            
            # 列出所有可用的集合（collection）
            # 集合类似于数据库中的表，用于组织相关文档
            collections = self.client.list_collections()
            logger.info(f"Available collections: {[c.name for c in collections]}")
            # 打印每个集合的文档数量
            for coll in collections:
                logger.info(f"Collection '{coll.name}' has {coll.count()} documents")
        # 捕获初始化过程中的异常
        except Exception as e:
            logger.error(f"Failed to initialize vector database: {e}")
            # 重新抛出异常，让调用者处理
            raise
    
    # 获取或创建集合方法
    # 集合（collection）是ChromaDB中用于存储相关文档的逻辑分组
    # @param name: 集合名称
    # @return: 返回集合对象
    def get_or_create_collection(self, name: str):
        try:
            # 获取或创建指定名称的集合
            # 如果集合不存在则创建，存在则直接获取
            return self.client.get_or_create_collection(
                name=name,
                # 设置集合的元数据
                # hnsw:space: cosine表示使用余弦相似度计算向量距离
                # 余弦相似度适用于文本语义相似度计算
                metadata={"hnsw:space": "cosine"}
            )
        except Exception as e:
            logger.error(f"Failed to get or create collection {name}: {e}")
            raise
    
    # 添加文档方法
    # 将文档添加到指定集合中，ChromaDB会自动生成向量并存储
    # @param collection_name: 目标集合名称
    # @param documents: 文档内容列表，每个文档会被转换为向量
    # @param metadatas: 元数据列表，每个文档对应的元数据（如类别、标题等）
    # @param ids: 文档ID列表，每个文档的唯一标识符
    def add_documents(
        self,
        collection_name: str,
        documents: List[str],
        metadatas: List[Dict],
        ids: List[str]
    ):
        try:
            # 获取目标集合
            collection = self.get_or_create_collection(collection_name)
            # 添加文档到集合
            # ChromaDB会自动：
            # 1. 将文本转换为向量嵌入（embedding）
            # 2. 将向量和元数据存储到数据库
            # 3. 建立向量索引以支持快速相似度搜索
            collection.add(
                documents=documents,   # 文本内容列表
                metadatas=metadatas,   # 元数据列表（每个文档一个）
                ids=ids                # 文档ID列表（必须唯一）
            )
            logger.info(f"Added {len(documents)} documents to {collection_name}")
        except Exception as e:
            logger.error(f"Failed to add documents: {e}")
            raise
    
    # 查询方法
    # 根据查询文本搜索相似的文档
    # @param collection_name: 要查询的集合名称
    # @param query_text: 查询文本，会被转换为向量进行相似度搜索
    # @param n_results: 返回的结果数量，默认为5
    # @param where: 可选的过滤条件，用于元数据过滤
    # @return: 返回查询结果字典
    def query(
        self,
        collection_name: str,
        query_text: str,
        n_results: int = 5,
        where: Optional[Dict] = None
    ) -> Dict:
        try:
            # 获取目标集合
            collection = self.get_or_create_collection(collection_name)
            # 执行向量相似度查询
            # ChromaDB会：
            # 1. 将query_text转换为向量
            # 2. 在集合中搜索最相似的向量
            # 3. 返回相似度最高的n_results个文档
            results = collection.query(
                query_texts=[query_text],  # 查询文本列表
                n_results=n_results,        # 返回结果数量
                where=where                # 可选的元数据过滤条件
            )
            return results
        except Exception as e:
            logger.error(f"Failed to query collection: {e}")
            raise
    
    # 删除集合方法
    # 删除指定的集合及其中的所有文档
    # @param collection_name: 要删除的集合名称
    def delete_collection(self, collection_name: str):
        try:
            # 删除指定集合
            self.client.delete_collection(collection_name)
            logger.info(f"Deleted collection {collection_name}")
        except Exception as e:
            logger.error(f"Failed to delete collection: {e}")
            raise
    
    # 获取集合文档数量方法
    # 返回指定集合中的文档总数
    # @param collection_name: 集合名称
    # @return: 集合中的文档数量，失败返回0
    def get_collection_count(self, collection_name: str) -> int:
        try:
            # 获取目标集合
            collection = self.get_or_create_collection(collection_name)
            # 返回集合中的文档数量
            return collection.count()
        except Exception as e:
            logger.error(f"Failed to get collection count: {e}")
            # 返回0表示获取失败
            return 0


# 创建全局向量数据库实例
# 由于VectorDB使用单例模式，这里创建的实例是整个应用的唯一实例
# 所有需要使用向量数据库的地方都引用这个实例
vector_db = VectorDB()

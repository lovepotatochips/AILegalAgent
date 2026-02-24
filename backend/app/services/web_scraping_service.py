import httpx
from bs4 import BeautifulSoup
from typing import List, Dict
from sqlalchemy.orm import Session
from app.models.law import LawArticle, LawType
import re
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class WebScrapingService:
    def __init__(self, db: Session):
        self.db = db
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    async def fetch_law_from_npc(self, law_name: str) -> List[Dict]:
        try:
            url = f"https://www.npc.gov.cn/npc/c2/c3084/{law_name}.shtml"
            async with httpx.AsyncClient(headers=self.headers, timeout=30.0) as client:
                response = await client.get(url)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.text, 'lxml')
                return self._parse_npc_law(soup, law_name)
        except Exception as e:
            logger.error(f"Failed to fetch law from NPC: {e}")
            return []
    
    def _parse_npc_law(self, soup: BeautifulSoup, law_name: str) -> List[Dict]:
        articles = []
        
        title_tag = soup.find('h1')
        full_law_name = title_tag.text.strip() if title_tag else law_name
        
        content_div = soup.find('div', class_='zwnr')
        if not content_div:
            content_div = soup.find('div', id='content')
        
        if content_div:
            article_pattern = re.compile(r'第[一二三四五六七八九十百千]+[条章节]')
            paragraphs = content_div.find_all('p')
            
            current_article = None
            for p in paragraphs:
                text = p.get_text(strip=True)
                
                match = article_pattern.match(text)
                if match:
                    if current_article:
                        articles.append(current_article)
                    
                    current_article = {
                        'law_name': full_law_name,
                        'article_number': match.group(),
                        'title': '',
                        'content': text,
                        'law_type': self._determine_law_type(full_law_name)
                    }
                elif current_article:
                    if not current_article['title'] and len(text) < 50:
                        current_article['title'] = text
                    else:
                        current_article['content'] += '\n' + text
            
            if current_article:
                articles.append(current_article)
        
        return articles
    
    async def fetch_law_from_gov(self, law_name: str) -> List[Dict]:
        try:
            search_url = f"https://www.gov.cn/sousuo/search?q={law_name}"
            async with httpx.AsyncClient(headers=self.headers, timeout=30.0) as client:
                response = await client.get(search_url)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.text, 'lxml')
                result_links = soup.find_all('a', href=re.compile(r'gov\.cn.*content'))
                
                if result_links:
                    law_url = result_links[0]['href']
                    if not law_url.startswith('http'):
                        law_url = 'https://www.gov.cn' + law_url
                    
                    response = await client.get(law_url)
                    soup = BeautifulSoup(response.text, 'lxml')
                    return self._parse_gov_law(soup, law_name)
                
                return []
        except Exception as e:
            logger.error(f"Failed to fetch law from GOV: {e}")
            return []
    
    def _parse_gov_law(self, soup: BeautifulSoup, law_name: str) -> List[Dict]:
        articles = []
        
        title_tag = soup.find('h1') or soup.find('title')
        full_law_name = title_tag.text.strip() if title_tag else law_name
        
        content_div = soup.find('div', class_='content') or soup.find('div', id='content')
        
        if content_div:
            article_pattern = re.compile(r'第[一二三四五六七八九十百千]+[条章节]')
            text = content_div.get_text(separator='\n', strip=True)
            
            sections = article_pattern.split(text)[1:]
            for i, section in enumerate(sections):
                if section.strip():
                    match = article_pattern.search(text)
                    if match:
                        article_number = match.group()
                    else:
                        article_number = f"第{i+1}条"
                    
                    articles.append({
                        'law_name': full_law_name,
                        'article_number': article_number,
                        'title': '',
                        'content': section.strip(),
                        'law_type': self._determine_law_type(full_law_name)
                    })
        
        return articles
    
    def _determine_law_type(self, law_name: str) -> LawType:
        law_name_lower = law_name.lower()
        
        if any(keyword in law_name for keyword in ['刑法', '刑事诉讼法', '治安管理处罚法']):
            return LawType.CRIMINAL
        elif any(keyword in law_name for keyword in ['民法', '合同法', '物权法', '侵权责任法', '民事诉讼法']):
            return LawType.CIVIL
        elif any(keyword in law_name for keyword in ['劳动法', '劳动合同法', '社会保险法']):
            return LawType.LABOR
        elif any(keyword in law_name for keyword in ['公司法', '证券法', '破产法', '合伙企业法']):
            return LawType.COMMERCIAL
        elif any(keyword in law_name for keyword in ['行政法', '行政许可法', '行政处罚法', '行政诉讼法']):
            return LawType.ADMINISTRATIVE
        else:
            return LawType.OTHER
    
    async def save_laws_to_db(self, laws: List[Dict]) -> int:
        saved_count = 0
        for law_data in laws:
            try:
                existing = self.db.query(LawArticle).filter(
                    LawArticle.law_name == law_data['law_name'],
                    LawArticle.article_number == law_data['article_number']
                ).first()
                
                if existing:
                    existing.content = law_data['content']
                    existing.law_type = law_data['law_type']
                    existing.title = law_data['title']
                else:
                    new_law = LawArticle(
                        law_name=law_data['law_name'],
                        article_number=law_data['article_number'],
                        title=law_data['title'],
                        content=law_data['content'],
                        law_type=law_data['law_type']
                    )
                    self.db.add(new_law)
                    saved_count += 1
                
                self.db.commit()
            except Exception as e:
                logger.error(f"Failed to save law: {e}")
                self.db.rollback()
        
        return saved_count
    
    async def fetch_and_save_law(self, law_name: str, source: str = "npc") -> int:
        if source == "npc":
            laws = await self.fetch_law_from_npc(law_name)
        elif source == "gov":
            laws = await self.fetch_law_from_gov(law_name)
        else:
            laws = await self.fetch_law_from_npc(law_name)
            if not laws:
                laws = await self.fetch_law_from_gov(law_name)
        
        if laws:
            saved_count = await self.save_laws_to_db(laws)
            logger.info(f"Saved {saved_count} articles for {law_name}")
            return saved_count
        
        logger.warning(f"No articles found for {law_name}")
        return 0
    
    async def fetch_common_laws(self) -> Dict[str, int]:
        common_laws = [
            "中华人民共和国民法典",
            "中华人民共和国刑法",
            "中华人民共和国劳动合同法",
            "中华人民共和国公司法",
            "中华人民共和国合同法",
            "中华人民共和国民事诉讼法",
            "中华人民共和国刑事诉讼法",
            "中华人民共和国行政诉讼法",
            "中华人民共和国治安管理处罚法",
            "中华人民共和国道路交通安全法"
        ]
        
        results = {}
        for law_name in common_laws:
            try:
                count = await self.fetch_and_save_law(law_name)
                results[law_name] = count
            except Exception as e:
                logger.error(f"Failed to fetch {law_name}: {e}")
                results[law_name] = 0
        
        return results

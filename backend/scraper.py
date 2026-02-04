"""
Wikipedia article scraper using BeautifulSoup.
Extracts title, summary, sections, and full text content.
"""

import re
import requests
from bs4 import BeautifulSoup
from typing import Dict, List, Optional, Tuple
from urllib.parse import urlparse


class WikipediaScraper:
    """
    Scraper for Wikipedia articles using BeautifulSoup.
    Extracts structured content and cleans HTML.
    """
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'WikiQuizApp/1.0 (Educational Purpose)'
        })
    
    def is_wikipedia_url(self, url: str) -> bool:
        """
        Validate if URL is from Wikipedia.
        
        Args:
            url: URL to validate
            
        Returns:
            True if URL is from Wikipedia domain
        """
        try:
            parsed = urlparse(url)
            return 'wikipedia.org' in parsed.netloc.lower()
        except Exception:
            return False
    
    def scrape_article(self, url: str) -> Dict:
        """
        Scrape Wikipedia article and extract structured content.
        
        Args:
            url: Wikipedia article URL
            
        Returns:
            Dictionary containing article data
            
        Raises:
            ValueError: If URL is invalid or not Wikipedia
            requests.RequestException: If scraping fails
        """
        if not self.is_wikipedia_url(url):
            raise ValueError("URL must be from Wikipedia")
        
        try:
            # Fetch the page
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            # Parse HTML
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract article data
            title = self._extract_title(soup)
            summary = self._extract_summary(soup)
            sections = self._extract_sections(soup)
            key_entities = self._extract_key_entities(soup)
            full_text = self._extract_full_text(soup)
            
            return {
                'url': url,
                'title': title,
                'summary': summary,
                'sections': sections,
                'key_entities': key_entities,
                'full_text': full_text,
                'raw_html': str(soup)  # Optional: store raw HTML
            }
            
        except requests.RequestException as e:
            raise requests.RequestException(f"Failed to scrape article: {str(e)}")
    
    def _extract_title(self, soup: BeautifulSoup) -> str:
        """Extract article title."""
        title_elem = soup.find('h1', {'class': 'firstHeading'})
        if title_elem:
            return title_elem.get_text().strip()
        
        # Fallback to page title
        title_elem = soup.find('title')
        if title_elem:
            title = title_elem.get_text().strip()
            # Remove " - Wikipedia" suffix
            return re.sub(r'\s*-\s*Wikipedia.*$', '', title)
        
        return "Unknown Title"
    
    def _extract_summary(self, soup: BeautifulSoup) -> str:
        """
        Extract article summary (first paragraph).
        """
        # Find the main content div
        content_div = soup.find('div', {'class': 'mw-parser-output'})
        if not content_div:
            return ""
        
        # Find first paragraph that's not empty or a disambiguation notice
        paragraphs = content_div.find_all('p')
        for p in paragraphs:
            text = self._clean_text(p.get_text())
            if len(text) > 50 and not text.lower().startswith('for other uses'):
                return text
        
        return ""
    
    def _extract_sections(self, soup: BeautifulSoup) -> List[str]:
        """
        Extract section headings from the article.
        """
        sections = []
        
        # Find all heading elements (h2, h3, h4)
        headings = soup.find_all(['h2', 'h3', 'h4'])
        
        for heading in headings:
            # Skip edit links and other non-content headings
            if heading.find('span', {'class': 'mw-editsection'}):
                heading.find('span', {'class': 'mw-editsection'}).decompose()
            
            text = heading.get_text().strip()
            if text and text not in ['Contents', 'References', 'External links', 'See also']:
                sections.append(text)
        
        return sections
    
    def _extract_key_entities(self, soup: BeautifulSoup) -> Dict[str, List[str]]:
        """
        Extract key entities (people, organizations, locations) from the article.
        This is a simplified extraction based on Wikipedia link patterns.
        """
        entities = {
            'people': [],
            'organizations': [],
            'locations': []
        }
        
        # Find all Wikipedia links
        links = soup.find_all('a', href=re.compile(r'^/wiki/'))
        
        for link in links:
            href = link.get('href', '')
            text = link.get_text().strip()
            
            if not text or len(text) < 2:
                continue
            
            # Simple heuristics for entity classification
            if any(keyword in href.lower() for keyword in ['category:people', 'category:births', 'category:deaths']):
                if text not in entities['people']:
                    entities['people'].append(text)
            elif any(keyword in href.lower() for keyword in ['category:organizations', 'category:companies']):
                if text not in entities['organizations']:
                    entities['organizations'].append(text)
            elif any(keyword in href.lower() for keyword in ['category:cities', 'category:countries', 'geography']):
                if text not in entities['locations']:
                    entities['locations'].append(text)
        
        # Limit to top 10 entities per category
        for category in entities:
            entities[category] = entities[category][:10]
        
        return entities
    
    def _extract_full_text(self, soup: BeautifulSoup) -> str:
        """
        Extract and clean full article text.
        """
        # Find the main content div
        content_div = soup.find('div', {'class': 'mw-parser-output'})
        if not content_div:
            return ""
        
        # Remove unwanted elements
        for element in content_div.find_all(['table', 'div', 'span'], 
                                          {'class': ['navbox', 'infobox', 'mw-editsection', 
                                                   'reference', 'reflist', 'navbox-group']}):
            element.decompose()
        
        # Remove reference links [1], [2], etc.
        for sup in content_div.find_all('sup', {'class': 'reference'}):
            sup.decompose()
        
        # Extract text from paragraphs
        paragraphs = content_div.find_all('p')
        full_text = []
        
        for p in paragraphs:
            text = self._clean_text(p.get_text())
            if text:
                full_text.append(text)
        
        return '\n\n'.join(full_text)
    
    def _clean_text(self, text: str) -> str:
        """
        Clean extracted text by removing citations and extra whitespace.
        """
        if not text:
            return ""
        
        # Remove citation markers [1], [2], etc.
        text = re.sub(r'\[\d+\]', '', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove leading/trailing whitespace
        text = text.strip()
        
        return text
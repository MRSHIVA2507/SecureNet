from flask import Flask, render_template, request
import requests
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import re

app = Flask(__name__)

# Initialize variables for total searches and top searches
total_searches = 0
top_searches = []

class WebsiteAnalyzer:
    def __init__(self, url):
        self.url = self.clean_url(url)
        self.soup = None
        self.response = None
        self.start_time = 0
        self.data = {}

    def clean_url(self, url):
        """Ensure URL has the correct protocol."""
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        return url

    def analyze(self):
        """Perform full website analysis."""
        self.start_time = time.time()
        try:
            # User agent to avoid being blocked
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            self.response = requests.get(self.url, timeout=10, headers=headers)
            self.response.raise_for_status()
            
            self.data['load_time'] = round((time.time() - self.start_time) * 1000, 2)
            self.data['page_size'] = round(len(self.response.content) / 1024, 2)
            
            self.soup = BeautifulSoup(self.response.text, "html.parser")

            self._extract_basic_info()
            self._extract_advanced_seo()
            self._extract_social_media()
            self._extract_security_tech()
            self._extract_content_metrics()

            self.data['url'] = self.url
            return self.data

        except requests.exceptions.ConnectionError:
            return {"error": "Failed to connect to the website. Check the URL or your internet connection."}
        except requests.exceptions.Timeout:
            return {"error": "Request timed out. The website might be slow or blocking requests."}
        except requests.exceptions.HTTPError as e:
            return {"error": f"HTTP Error: {e}"}
        except requests.exceptions.RequestException as e:
            return {"error": f"Error accessing the website: {e}"}
        except Exception as e:
            return {"error": f"An unexpected error occurred: {str(e)}"}

    def _extract_basic_info(self):
        """Extract title, description, keywords, author."""
        self.data['title'] = self.soup.title.string.strip() if self.soup.title else "N/A"
        
        desc_tag = self.soup.find("meta", attrs={"name": "description"})
        self.data['description'] = desc_tag["content"].strip() if desc_tag and "content" in desc_tag.attrs else "N/A"

        keywords_tag = self.soup.find("meta", attrs={"name": "keywords"})
        self.data['keywords'] = keywords_tag["content"].strip() if keywords_tag and "content" in keywords_tag.attrs else "N/A"

        author_tag = self.soup.find("meta", attrs={"name": "author"})
        self.data['author'] = author_tag["content"].strip() if author_tag and "content" in author_tag.attrs else "N/A"

        # Favicon
        icon_link = self.soup.find("link", rel=lambda x: x and 'icon' in x.lower())
        favicon = icon_link['href'] if icon_link and 'href' in icon_link.attrs else None
        if favicon:
             self.data['favicon'] = urljoin(self.url, favicon)
        else:
             self.data['favicon'] = None

    def _extract_advanced_seo(self):
        """Extract OG tags, Robots, Viewport, Canonical."""
        # Open Graph
        og_title_tag = self.soup.find("meta", property="og:title")
        self.data['og_title'] = og_title_tag["content"].strip() if og_title_tag and "content" in og_title_tag.attrs else "N/A"

        og_desc_tag = self.soup.find("meta", property="og:description")
        self.data['og_description'] = og_desc_tag["content"].strip() if og_desc_tag and "content" in og_desc_tag.attrs else "N/A"
        
        og_image_tag = self.soup.find("meta", property="og:image")
        self.data['og_image'] = urljoin(self.url, og_image_tag["content"].strip()) if og_image_tag and "content" in og_image_tag.attrs else None

        # Robots & Viewport
        robots_tag = self.soup.find("meta", attrs={"name": "robots"})
        self.data['robots'] = robots_tag["content"].strip() if robots_tag and "content" in robots_tag.attrs else "Not Specified"

        viewport_tag = self.soup.find("meta", attrs={"name": "viewport"})
        self.data['viewport'] = viewport_tag["content"].strip() if viewport_tag and "content" in viewport_tag.attrs else "Not Specified"

        # Canonical
        canonical_tag = self.soup.find("link", rel="canonical")
        self.data['canonical'] = canonical_tag["href"].strip() if canonical_tag and "href" in canonical_tag.attrs else "Not Specified"

    def _extract_social_media(self):
        """Extract social media links."""
        social_platforms = {
            'facebook': r'facebook\.com',
            'twitter': r'(twitter\.com|x\.com)',
            'instagram': r'instagram\.com',
            'linkedin': r'linkedin\.com',
            'youtube': r'youtube\.com',
            'github': r'github\.com'
        }
        
        found_socials = {}
        all_links = self.soup.find_all('a', href=True)
        
        for link in all_links:
            href = link['href']
            for platform, pattern in social_platforms.items():
                if re.search(pattern, href, re.IGNORECASE):
                    if platform not in found_socials:
                        found_socials[platform] = href
        
        self.data['social_links'] = found_socials

    def _extract_security_tech(self):
        """Check headers and detect basic tech."""
        # Security Headers
        headers = self.response.headers
        self.data['security'] = {
            'https': self.url.startswith('https'),
            'x_frame_options': headers.get('X-Frame-Options', 'Missing'),
            'strict_transport_security': headers.get('Strict-Transport-Security', 'Missing'),
            'content_security_policy': headers.get('Content-Security-Policy', 'Missing'),
            'server': headers.get('Server', 'Unknown')
        }

        # Simple Tech Detection
        tech_stack = []
        html_text = self.response.text.lower()
        
        tech_signals = {
            'WordPress': 'wp-content',
            'Bootstrap': 'bootstrap.min.css',
            'Tailwind CSS': 'tailwind',
            'React': 'react-dom',
            'Vue.js': 'vue.js',
            'jQuery': 'jquery',
            'Google Analytics': 'google-analytics.com'
        }

        for tech, signal in tech_signals.items():
            if signal in html_text:
                tech_stack.append(tech)
        
        # Check X-Powered-By
        if 'X-Powered-By' in headers:
            tech_stack.append(headers['X-Powered-By'])

        self.data['tech_stack'] = list(set(tech_stack)) # Remove duplicates

    def _extract_content_metrics(self):
        """Count headings, links, images, and words."""
        # Headings
        self.data['h1_count'] = len(self.soup.find_all('h1'))
        self.data['h2_count'] = len(self.soup.find_all('h2'))
        self.data['h3_count'] = len(self.soup.find_all('h3'))

        # Links
        all_links = self.soup.find_all('a', href=True)
        self.data['total_links'] = len(all_links)
        
        domain = urlparse(self.url).netloc
        internal = 0
        external = 0
        
        for link in all_links:
            href = link['href']
            if href.startswith('/') or domain in href:
                internal += 1
            else:
                external += 1
        
        self.data['internal_links'] = internal
        self.data['external_links'] = external

        # Images
        all_images = self.soup.find_all('img')
        self.data['total_images'] = len(all_images)
        self.data['missing_alt'] = sum(1 for img in all_images if not img.get('alt'))

        # Word Count (rough estimate)
        text = self.soup.get_text(" ", strip=True)
        word_count = len(text.split())
        self.data['word_count'] = word_count


@app.route("/", methods=["GET", "POST"])
def index():
    global total_searches
    global top_searches

    website_info = None
    if request.method == "POST":
        url = request.form.get("url", "").strip()
        if url:
            analyzer = WebsiteAnalyzer(url)
            website_info = analyzer.analyze()

            # Only update stats if no error
            if 'error' not in website_info:
                total_searches += 1
                if website_info['url'] not in top_searches:
                    top_searches.insert(0, website_info['url'])
                if len(top_searches) > 5:
                    top_searches = top_searches[:5]

    return render_template("index3.html", website_info=website_info, total_searches=total_searches, top_searches=top_searches)

if __name__ == "__main__":
    app.run(debug=True)

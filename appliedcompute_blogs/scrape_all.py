#!/usr/bin/env python3
"""
Scrape all pages from appliedcompute.com that are NOT already in posts.json,
convert to markdown, and save to posts_md_new/
"""

import json
import os
import re
import time
import urllib.request
from pathlib import Path
from html.parser import HTMLParser

# All URLs from sitemap
SITEMAP_URLS = [
    "https://www.appliedcompute.com/",
    "https://www.appliedcompute.com/blog",
    "https://www.appliedcompute.com/old-home",
    "https://www.appliedcompute.com/research/inference-benchmark",
    "https://www.appliedcompute.com/platform/ari",
    "https://www.appliedcompute.com/research/staleness-in-fully-async-rl",
    "https://www.appliedcompute.com/research/relevance-masked-self-distillation",
    "https://www.appliedcompute.com/company/its-time-to-get-specific",
    "https://www.appliedcompute.com/research/training-an-agentic-router",
    "https://www.appliedcompute.com/platform/bring-your-own-harness-to-ac2",
    "https://www.appliedcompute.com/research/continued-training-with-entropy-preserving-rl",
    "https://www.appliedcompute.com/company/moats-need-models",
    "https://www.appliedcompute.com/research/neural-cheat-sheets-learning-to-summarize-with-reinforcement-learning",
    "https://www.appliedcompute.com/company/unlocking-the-ai-overhang",
    "https://www.appliedcompute.com/research/memory-in-the-wild",
    "https://www.appliedcompute.com/research/speeding-up-rl-with-high-leverage-samples",
    "https://www.appliedcompute.com/research/remember-refine-retrieve",
    "https://www.appliedcompute.com/company/fundraise",
    "https://www.appliedcompute.com/platform/productionizing-self-distillation-methods",
    "https://www.appliedcompute.com/platform/scaling-rl-training-multi-agent-systems",
    "https://www.appliedcompute.com/case-studies/harvey-review-table",
    "https://www.appliedcompute.com/case-studies/nvidia",
    "https://www.appliedcompute.com/case-studies/mercor",
    "https://www.appliedcompute.com/case-studies/harvey",
    "https://www.appliedcompute.com/case-studies/doordash",
    "https://www.appliedcompute.com/case-studies/cognition",
]

# Load existing posts to skip
SCRIPT_DIR = Path(__file__).parent
POSTS_JSON = SCRIPT_DIR / "posts.json"
OUTPUT_DIR = SCRIPT_DIR / "posts_md_new"


def get_existing_urls():
    """Get URLs already scraped in posts.json"""
    if POSTS_JSON.exists():
        with open(POSTS_JSON) as f:
            posts = json.load(f)
        return {p["url"] for p in posts}
    return set()


class SimpleHTMLToText(HTMLParser):
    """Simple HTML to text converter that extracts readable content."""
    
    def __init__(self):
        super().__init__()
        self.result = []
        self.skip_tags = {'script', 'style', 'nav', 'footer', 'header', 'noscript', 'svg', 'path'}
        self.skip_depth = 0
        self.current_tag = None
        self.in_heading = False
        self.heading_level = 0
        
    def handle_starttag(self, tag, attrs):
        if tag in self.skip_tags:
            self.skip_depth += 1
            return
        if self.skip_depth > 0:
            return
            
        self.current_tag = tag
        
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.in_heading = True
            self.heading_level = int(tag[1])
            self.result.append('\n' + '#' * self.heading_level + ' ')
        elif tag == 'p':
            self.result.append('\n\n')
        elif tag == 'br':
            self.result.append('\n')
        elif tag == 'li':
            self.result.append('\n- ')
        elif tag == 'a':
            attrs_dict = dict(attrs)
            href = attrs_dict.get('href', '')
            if href and not href.startswith('#') and not href.startswith('javascript'):
                self.result.append('[')
        elif tag in ('strong', 'b'):
            self.result.append('**')
        elif tag in ('em', 'i'):
            self.result.append('*')
        elif tag == 'code':
            self.result.append('`')
        elif tag == 'pre':
            self.result.append('\n```\n')
        elif tag == 'blockquote':
            self.result.append('\n> ')
        elif tag == 'img':
            attrs_dict = dict(attrs)
            alt = attrs_dict.get('alt', '')
            src = attrs_dict.get('src', '')
            if alt or src:
                self.result.append(f'\n![{alt}]({src})\n')
    
    def handle_endtag(self, tag):
        if tag in self.skip_tags:
            self.skip_depth -= 1
            return
        if self.skip_depth > 0:
            return
            
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.in_heading = False
            self.result.append('\n')
        elif tag == 'pre':
            self.result.append('\n```\n')
        elif tag in ('strong', 'b'):
            self.result.append('**')
        elif tag in ('em', 'i'):
            self.result.append('*')
        elif tag == 'code':
            self.result.append('`')
        elif tag == 'a':
            self.result.append(']')  # simplified - no href tracking
        elif tag == 'p':
            self.result.append('\n')
    
    def handle_data(self, data):
        if self.skip_depth > 0:
            return
        self.result.append(data)
    
    def get_text(self):
        text = ''.join(self.result)
        # Clean up excessive whitespace
        text = re.sub(r'\n{3,}', '\n\n', text)
        text = re.sub(r' {2,}', ' ', text)
        return text.strip()


def fetch_url(url):
    """Fetch a URL and return HTML content."""
    try:
        req = urllib.request.Request(
            url,
            headers={'User-Agent': 'Mozilla/5.0 (compatible; research-scraper/1.0)'}
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read().decode('utf-8', errors='replace')
    except Exception as e:
        print(f"  ERROR fetching {url}: {e}")
        return None


def html_to_markdown(html_content, url):
    """Convert HTML to a basic markdown representation."""
    parser = SimpleHTMLToText()
    parser.feed(html_content)
    text = parser.get_text()
    
    # Add source URL as front matter
    md = f"---\nsource: \"{url}\"\n---\n\n{text}"
    return md


def url_to_filename(url):
    """Convert URL to a safe filename."""
    # Remove protocol and domain
    path = url.replace("https://www.appliedcompute.com", "").replace("https://appliedcompute.com", "")
    if not path or path == "/":
        return "homepage.md"
    # Clean up
    path = path.strip("/")
    path = path.replace("/", "__")
    return f"{path}.md"


def main():
    existing_urls = get_existing_urls()
    print(f"Found {len(existing_urls)} already-scraped URLs in posts.json")
    
    # Determine which URLs to scrape (those not in posts.json)
    # Also normalize URLs for comparison
    normalized_existing = set()
    for u in existing_urls:
        normalized_existing.add(u.rstrip("/"))
    
    urls_to_scrape = []
    for url in SITEMAP_URLS:
        normalized = url.rstrip("/")
        if normalized not in normalized_existing:
            urls_to_scrape.append(url)
    
    # Also include all blog posts even if already scraped - to get fresh content
    # Actually let's just scrape everything that's NEW
    print(f"URLs to scrape (not in posts.json): {len(urls_to_scrape)}")
    for u in urls_to_scrape:
        print(f"  - {u}")
    
    if not urls_to_scrape:
        print("\nAll sitemap URLs are already in posts.json.")
        print("Scraping ALL pages anyway to get the latest content...")
        urls_to_scrape = SITEMAP_URLS
    
    # Create output directory
    OUTPUT_DIR.mkdir(exist_ok=True)
    
    # Scrape each URL
    results = []
    for i, url in enumerate(urls_to_scrape):
        print(f"\n[{i+1}/{len(urls_to_scrape)}] Fetching: {url}")
        html = fetch_url(url)
        if html is None:
            continue
        
        md = html_to_markdown(html, url)
        filename = url_to_filename(url)
        output_path = OUTPUT_DIR / filename
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(md)
        
        print(f"  Saved: {output_path} ({len(md)} bytes)")
        results.append({"url": url, "file": filename, "size": len(md)})
        
        # Be polite
        time.sleep(1)
    
    # Summary
    print(f"\n{'='*60}")
    print(f"Done! Scraped {len(results)} pages to {OUTPUT_DIR}/")
    print(f"{'='*60}")
    for r in results:
        print(f"  {r['file']} ({r['size']} bytes)")


if __name__ == "__main__":
    main()

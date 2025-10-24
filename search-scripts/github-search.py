#!/usr/bin/env python3
"""
GitHub Search Script untuk mencari kebocoran OpenAI API Key
"""

import requests
import json
import time
import re
from typing import List, Dict, Any

class GitHubOpenAISearcher:
    def __init__(self, github_token: str = None):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'OpenAI-Key-Finder/1.0',
            'Accept': 'application/vnd.github.v3+json'
        })
        
        if github_token:
            self.session.headers['Authorization'] = f'token {github_token}'
        
        self.api_key_pattern = re.compile(r'sk-[a-zA-Z0-9]{20,}')
        self.openai_patterns = [
            r'OPENAI_API_KEY\s*[=:]\s*["\']?sk-[a-zA-Z0-9]{20,}["\']?',
            r'openai_api_key\s*[=:]\s*["\']?sk-[a-zA-Z0-9]{20,}["\']?',
            r'OPENAI-API-KEY\s*[=:]\s*["\']?sk-[a-zA-Z0-9]{20,}["\']?',
            r'openai-api-key\s*[=:]\s*["\']?sk-[a-zA-Z0-9]{20,}["\']?'
        ]
    
    def search_github(self, query: str, per_page: int = 100) -> List[Dict[str, Any]]:
        """Search GitHub for the given query"""
        url = "https://api.github.com/search/code"
        params = {
            'q': query,
            'per_page': per_page,
            'sort': 'indexed',
            'order': 'desc'
        }
        
        try:
            response = self.session.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error searching GitHub: {e}")
            return {}
    
    def get_file_content(self, owner: str, repo: str, path: str) -> str:
        """Get the content of a specific file from GitHub"""
        url = f"https://api.github.com/repos/{owner}/{repo}/contents/{path}"
        
        try:
            response = self.session.get(url)
            response.raise_for_status()
            data = response.json()
            
            if data.get('type') == 'file':
                import base64
                content = base64.b64decode(data['content']).decode('utf-8')
                return content
        except Exception as e:
            print(f"Error getting file content: {e}")
        
        return ""
    
    def find_api_keys_in_content(self, content: str) -> List[Dict[str, Any]]:
        """Find OpenAI API keys in file content"""
        findings = []
        
        for pattern in self.openai_patterns:
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                full_match = match.group(0)
                api_key_match = self.api_key_pattern.search(full_match)
                
                if api_key_match:
                    api_key = api_key_match.group(0)
                    findings.append({
                        'api_key': api_key,
                        'full_match': full_match,
                        'pattern': pattern,
                        'position': match.span()
                    })
        
        return findings
    
    def search_openai_keys(self) -> List[Dict[str, Any]]:
        """Search for OpenAI API keys across GitHub"""
        queries = [
            '"OPENAI_API_KEY" "sk-"',
            '"openai_api_key" "sk-"',
            '"OPENAI-API-KEY" "sk-"',
            '"openai-api-key" "sk-"',
            'OPENAI_API_KEY sk-',
            'openai_api_key sk-',
            'OPENAI-API-KEY sk-',
            'openai-api-key sk-',
        ]
        
        all_findings = []
        
        for query in queries:
            print(f"Searching for: {query}")
            results = self.search_github(query)
            
            if 'items' in results:
                for item in results['items']:
                    repo_name = item['repository']['full_name']
                    file_path = item['path']
                    file_url = item['html_url']
                    
                    print(f"Found potential match in: {repo_name}/{file_path}")
                    
                    # Get file content
                    owner, repo = repo_name.split('/')
                    content = self.get_file_content(owner, repo, file_path)
                    
                    if content:
                        findings = self.find_api_keys_in_content(content)
                        for finding in findings:
                            finding.update({
                                'repository': repo_name,
                                'file_path': file_path,
                                'file_url': file_url,
                                'query_used': query
                            })
                            all_findings.append(finding)
                    
                    # Rate limiting
                    time.sleep(1)
        
        return all_findings
    
    def save_findings(self, findings: List[Dict[str, Any]], filename: str = 'github_findings.json'):
        """Save findings to JSON file"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(findings, f, indent=2, ensure_ascii=False)
        print(f"Findings saved to {filename}")
    
    def print_findings(self, findings: List[Dict[str, Any]]):
        """Print findings to console"""
        if not findings:
            print("No OpenAI API keys found.")
            return
        
        print(f"\nFound {len(findings)} potential OpenAI API key(s):")
        print("=" * 60)
        
        for i, finding in enumerate(findings, 1):
            print(f"\n{i}. Repository: {finding['repository']}")
            print(f"   File: {finding['file_path']}")
            print(f"   URL: {finding['file_url']}")
            print(f"   API Key: {finding['api_key']}")
            print(f"   Full Match: {finding['full_match']}")
            print(f"   Query Used: {finding['query_used']}")

def main():
    print("GitHub OpenAI API Key Searcher")
    print("==============================")
    print()
    
    # You can add your GitHub token here for higher rate limits
    github_token = None  # Add your token here if you have one
    
    searcher = GitHubOpenAISearcher(github_token)
    
    print("Starting search...")
    findings = searcher.search_openai_keys()
    
    searcher.print_findings(findings)
    searcher.save_findings(findings)
    
    print("\n⚠️  PERINGATAN:")
    print("Jika Anda menemukan API key yang bocor:")
    print("1. Jangan gunakan API key tersebut")
    print("2. Laporkan ke pemilik repository")
    print("3. Laporkan ke GitHub Security")
    print("4. Hapus API key dari repository")

if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
OpenAI API Key Finder Script
Script untuk mencari kebocoran OpenAI API key menggunakan berbagai metode pencarian
"""

import re
import requests
import json
import time
from urllib.parse import quote
from typing import List, Dict, Any

class OpenAIKeyFinder:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        # Pattern untuk mendeteksi OpenAI API key
        self.api_key_pattern = re.compile(r'sk-[a-zA-Z0-9]{20,}')
        self.openai_patterns = [
            r'OPENAI_API_KEY\s*[=:]\s*["\']?sk-[a-zA-Z0-9]{20,}["\']?',
            r'openai_api_key\s*[=:]\s*["\']?sk-[a-zA-Z0-9]{20,}["\']?',
            r'OPENAI-API-KEY\s*[=:]\s*["\']?sk-[a-zA-Z0-9]{20,}["\']?',
            r'openai-api-key\s*[=:]\s*["\']?sk-[a-zA-Z0-9]{20,}["\']?'
        ]
    
    def generate_google_dorks(self) -> List[str]:
        """Generate Google dork queries untuk mencari OpenAI API keys"""
        dorks = [
            # Basic searches
            '"OPENAI_API_KEY" "sk-"',
            '"openai_api_key" "sk-"',
            '"OPENAI-API-KEY" "sk-"',
            
            # With equals sign
            '"OPENAI_API_KEY=" "sk-"',
            '"openai_api_key=" "sk-"',
            '"OPENAI-API-KEY=" "sk-"',
            
            # File type specific
            'filetype:env "OPENAI_API_KEY" "sk-"',
            'filetype:json "OPENAI_API_KEY" "sk-"',
            'filetype:yaml "OPENAI_API_KEY" "sk-"',
            'filetype:yml "OPENAI_API_KEY" "sk-"',
            'filetype:toml "OPENAI_API_KEY" "sk-"',
            'filetype:ini "OPENAI_API_KEY" "sk-"',
            'filetype:txt "OPENAI_API_KEY" "sk-"',
            'filetype:log "OPENAI_API_KEY" "sk-"',
            
            # Site specific
            'site:github.com "OPENAI_API_KEY" "sk-"',
            'site:gitlab.com "OPENAI_API_KEY" "sk-"',
            'site:bitbucket.org "OPENAI_API_KEY" "sk-"',
            'site:pastebin.com "OPENAI_API_KEY" "sk-"',
            'site:hastebin.com "OPENAI_API_KEY" "sk-"',
            'site:dpaste.com "OPENAI_API_KEY" "sk-"',
            'site:justpaste.it "OPENAI_API_KEY" "sk-"',
            'site:paste.ee "OPENAI_API_KEY" "sk-"',
            
            # Exclude patterns
            '"OPENAI_API_KEY" "sk-" -"your-api-key-here"',
            '"OPENAI_API_KEY" "sk-" -"replace-with-your-key"',
            '"OPENAI_API_KEY" "sk-" -"YOUR_API_KEY"',
            
            # Pattern specific
            '"OPENAI_API_KEY" "sk-proj-"',
            '"OPENAI_API_KEY" "sk-or-"',
            '"openai" "sk-" "api" "key"',
            
            # Tutorial and examples
            '"OPENAI_API_KEY" "sk-" tutorial',
            '"OPENAI_API_KEY" "sk-" example',
            '"OPENAI_API_KEY" "sk-" demo',
            '"OPENAI_API_KEY" "sk-" sample',
        ]
        return dorks
    
    def generate_github_dorks(self) -> List[str]:
        """Generate GitHub specific dork queries"""
        dorks = [
            # Language specific
            '"OPENAI_API_KEY" "sk-" language:python',
            '"OPENAI_API_KEY" "sk-" language:javascript',
            '"OPENAI_API_KEY" "sk-" language:typescript',
            '"OPENAI_API_KEY" "sk-" language:java',
            '"OPENAI_API_KEY" "sk-" language:go',
            '"OPENAI_API_KEY" "sk-" language:php',
            '"OPENAI_API_KEY" "sk-" language:ruby',
            '"OPENAI_API_KEY" "sk-" language:rust',
            
            # Path specific
            '"OPENAI_API_KEY" "sk-" path:.env',
            '"OPENAI_API_KEY" "sk-" path:config',
            '"OPENAI_API_KEY" "sk-" path:secrets',
            '"OPENAI_API_KEY" "sk-" path:credentials',
            '"OPENAI_API_KEY" "sk-" path:settings',
            '"OPENAI_API_KEY" "sk-" path:env',
            
            # File extension specific
            '"OPENAI_API_KEY" "sk-" extension:env',
            '"OPENAI_API_KEY" "sk-" extension:json',
            '"OPENAI_API_KEY" "sk-" extension:yaml',
            '"OPENAI_API_KEY" "sk-" extension:yml',
            '"OPENAI_API_KEY" "sk-" extension:toml',
            '"OPENAI_API_KEY" "sk-" extension:ini',
            '"OPENAI_API_KEY" "sk-" extension:txt',
            '"OPENAI_API_KEY" "sk-" extension:log',
        ]
        return dorks
    
    def generate_shodan_dorks(self) -> List[str]:
        """Generate Shodan specific dork queries"""
        dorks = [
            '"OPENAI_API_KEY" "sk-"',
            '"openai_api_key" "sk-"',
            '"OPENAI-API-KEY" "sk-"',
            '"openai-api-key" "sk-"',
            '"OPENAI_API_KEY" "sk-" port:80',
            '"OPENAI_API_KEY" "sk-" port:443',
            '"OPENAI_API_KEY" "sk-" port:8080',
            '"OPENAI_API_KEY" "sk-" port:3000',
            '"OPENAI_API_KEY" "sk-" port:8000',
            '"OPENAI_API_KEY" "sk-" port:5000',
        ]
        return dorks
    
    def validate_api_key(self, api_key: str) -> bool:
        """Validate if the found string is a valid OpenAI API key format"""
        if not api_key.startswith('sk-'):
            return False
        
        if len(api_key) < 20:
            return False
        
        # Check if it contains only valid characters
        if not re.match(r'^sk-[a-zA-Z0-9]+$', api_key):
            return False
        
        return True
    
    def search_in_text(self, text: str) -> List[Dict[str, Any]]:
        """Search for OpenAI API keys in given text"""
        findings = []
        
        for pattern in self.openai_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                full_match = match.group(0)
                api_key_match = self.api_key_pattern.search(full_match)
                
                if api_key_match:
                    api_key = api_key_match.group(0)
                    if self.validate_api_key(api_key):
                        findings.append({
                            'api_key': api_key,
                            'full_match': full_match,
                            'pattern': pattern,
                            'position': match.span()
                        })
        
        return findings
    
    def save_dorks_to_file(self, filename: str = 'openai_dorks.txt'):
        """Save all generated dorks to a file"""
        all_dorks = []
        all_dorks.extend(self.generate_google_dorks())
        all_dorks.extend(self.generate_github_dorks())
        all_dorks.extend(self.generate_shodan_dorks())
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("# OpenAI API Key Dorks\n")
            f.write("# Generated by OpenAI Key Finder Script\n\n")
            
            f.write("## Google Dorks\n")
            for dork in self.generate_google_dorks():
                f.write(f"{dork}\n")
            
            f.write("\n## GitHub Dorks\n")
            for dork in self.generate_github_dorks():
                f.write(f"{dork}\n")
            
            f.write("\n## Shodan Dorks\n")
            for dork in self.generate_shodan_dorks():
                f.write(f"{dork}\n")
        
        print(f"Dorks saved to {filename}")
    
    def print_dorks(self):
        """Print all generated dorks to console"""
        print("=== GOOGLE DORKS ===")
        for i, dork in enumerate(self.generate_google_dorks(), 1):
            print(f"{i:2d}. {dork}")
        
        print("\n=== GITHUB DORKS ===")
        for i, dork in enumerate(self.generate_github_dorks(), 1):
            print(f"{i:2d}. {dork}")
        
        print("\n=== SHODAN DORKS ===")
        for i, dork in enumerate(self.generate_shodan_dorks(), 1):
            print(f"{i:2d}. {dork}")

def main():
    finder = OpenAIKeyFinder()
    
    print("OpenAI API Key Finder")
    print("====================")
    print()
    
    # Print dorks to console
    finder.print_dorks()
    
    # Save dorks to file
    finder.save_dorks_to_file()
    
    print("\n⚠️  PERINGATAN:")
    print("Gunakan dork ini hanya untuk tujuan keamanan dan audit yang sah.")
    print("Jangan gunakan untuk aktivitas ilegal atau merugikan orang lain.")
    print("Selalu patuhi hukum dan etika dalam melakukan pencarian keamanan.")

if __name__ == "__main__":
    main()
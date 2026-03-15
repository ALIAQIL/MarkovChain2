"""
Part 1: Data Acquisition
Fetch text from web sources for Markov chain training.

Classes: IIA, IDF, 2SCL (2025-2026)
"""

import requests
from bs4 import BeautifulSoup


def fetch_text(url: str, max_chars: int = 10000) -> str:
    """
    Fetch text content from a URL.
    
    Handles both plain text (.txt) and HTML pages.
    For HTML, extracts text from <p> tags.
    
    TODO: Implement this function
    Steps:
        1. Send HTTP GET request
        2. Check status code (200 = success)
        3. If content starts with '<', it's HTML -> parse with BeautifulSoup
        4. Otherwise, it's plain text -> use directly
        5. Return first max_chars characters
    
    Args:
        url: Web address to fetch
        max_chars: Maximum characters to return (for performance)
    
    Returns:
        Extracted text string
    
    Raises:
        Exception: If HTTP request fails
    """
    response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'})
    if(response.status_code!=200):
        print("Fetching failed!")
        exit(1)
    
    content = response.text
    if(content[0]=='<'):
        clean_text = ''.join(BeautifulSoup(content,"html.parser").stripped_strings)
    else:
        clean_text = content
    return clean_text[:max_chars]


def main():
    # Test URLs - choose one:
    # English: "https://www.gutenberg.org/files/1342/1342-0.txt" (Pride and Prejudice)
    # French: "https://www.gutenberg.org/files/14155/14155-0.txt" (Le Rouge et le Noir)
    
    test_url = "https://www.gutenberg.org/files/1342/1342-0.txt"
    
    try:
        text = fetch_text(test_url, max_chars=5000)
        print(f"Successfully fetched {len(text)} characters")
        print(f"Preview: {text[:200]}...")
        return text
    except Exception as e:
        print(f"Error: {e}")
        return None


if __name__ == "__main__":
    main()
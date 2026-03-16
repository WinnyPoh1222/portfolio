import urllib.request
import re
import sys

def get_html(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'})
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            return response.read().decode('utf-8', errors='ignore')
    except Exception as e:
        return f"Error: {str(e)}"

def scout_linkedin():
    print("## 🛡️ LinkedIn Hits (Latest)")
    url = "https://www.linkedin.com/jobs/search/?keywords=Cybersecurity&location=Israel&f_E=1%2C2&sortBy=DD"
    html = get_html(url)
    if "Error" in html:
        print(f"- LinkedIn access failed: {html}")
        return
    
    # Extract views links which are reliable in guest mode
    links = re.findall(r'https://il.linkedin.com/jobs/view/[^\s\"?]+', html)
    unique_links = list(dict.fromkeys([l.split('?')[0] for l in links]))
    
    if not unique_links:
        print("- No new LinkedIn jobs found via current scraper.")
    else:
        for link in unique_links[:5]:
            title_part = link.split('/')[-1].replace('-', ' ').title()
            print(f"* **{title_part}**\n  [Link]({link})")

def scout_indeed():
    print("\n## 🛡️ Indeed Israel Hits")
    # Indeed is notoriously hard to scrape with urllib, but we'll try a simplified query
    url = "https://il.indeed.com/jobs?q=cyber+security&l=Israel&sort=date"
    # Note: Indeed usually blocks urllib immediately; this is a best-effort attempt
    print("- Indeed search initiated (Checking for anti-bot blocks...)")
    html = get_html(url)
    if "hcaptcha" in html.lower() or "cloudflare" in html.lower():
        print("- Indeed search blocked by CAPTCHA/Protection.")
    else:
        # Very simple extraction for indeed
        titles = re.findall(r'jobTitle-.*?>(.*?)</span>', html)
        if titles:
            for t in titles[:3]:
                print(f"* {t}")
        else:
            print("- No direct indeed hits accessible via headless script.")

if __name__ == "__main__":
    scout_linkedin()
    scout_indeed()

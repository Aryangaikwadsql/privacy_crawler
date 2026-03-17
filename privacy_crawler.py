import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
import tldextract
import time

websites = [
    "https://www.google.com",
    "https://www.facebook.com",
    "https://www.amazon.in",
    "https://www.wikipedia.org",
    "https://www.reddit.com",
    "https://www.bbc.com",
    "https://www.nytimes.com",
    "https://www.flipkart.com",
    "https://www.microsoft.com",
    "https://www.apple.com",
    "https://www.instagram.com",
    "https://www.linkedin.com"
]

headers = {"User-Agent": "Mozilla/5.0"}

results = []

def get_domain(url):
    ext = tldextract.extract(url)
    return ext.domain + "." + ext.suffix

for site in websites:
    try:
        response = requests.get(site, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        scripts = soup.find_all("script", src=True)
        links = soup.find_all("link", href=True)
        images = soup.find_all("img", src=True)

        third_party = 0
        first_party = 0

        main_domain = get_domain(site)

        for tag in scripts + links + images:
            url = tag.get("src") or tag.get("href")
            if url and "http" in url:
                domain = get_domain(url)
                if domain != main_domain:
                    third_party += 1
                else:
                    first_party += 1

        results.append({
            "website": site,
            "first_party_requests": first_party,
            "third_party_requests": third_party,
            "total_requests": first_party + third_party
        })

        print("Crawled:", site)
        time.sleep(2)

    except Exception as e:
        print("Error:", site)

df = pd.DataFrame(results)

df.to_csv("privacy_dataset.csv", index=False)

print("\nDataset Saved\n")

print(df)

plt.figure()
plt.bar(df["website"], df["third_party_requests"])
plt.xticks(rotation=90)
plt.title("Third Party Tracking Requests per Website")
plt.tight_layout()
plt.savefig("tracker_graph.png")
plt.show()
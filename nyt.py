import time
import requests
import pandas as pd
from tqdm import tqdm

# =========================
# DIRECT API KEY (PUT YOUR KEY HERE)
# =========================
API_KEY = "EZlg1CC5XogrAvCPQthzmPhiQcMcoxutA54k6cA9AqczhNBG"

# =========================
# BASE CONFIG
# =========================
BASE_URL = "https://api.nytimes.com/svc/search/v2/articlesearch.json"

QUERY = "climate change"
BEGIN_DATE = "20240101"
END_DATE = "20241231"
MAX_PAGES = 10

# =========================
# FETCH FUNCTION
# =========================
def fetch_page(page):
    params = {
        "q": QUERY,
        "api-key": API_KEY.strip(),
        "page": page,
        "begin_date": BEGIN_DATE,
        "end_date": END_DATE
    }

    r = requests.get(BASE_URL, params=params)

    if r.status_code != 200:
        print(f"Error {r.status_code}: {r.text}")
        return []

    data = r.json()
    return data.get("response", {}).get("docs", [])

# =========================
# PARSE FUNCTION
# =========================
def parse(doc):
    return {
        "title": doc.get("headline", {}).get("main"),
        "abstract": doc.get("abstract"),
        "snippet": doc.get("snippet"),
        "date": doc.get("pub_date"),
        "section": doc.get("section_name"),
        "subsection": doc.get("subsection_name"),
        "source": doc.get("source"),
        "word_count": doc.get("word_count"),
        "url": doc.get("web_url"),
        "author": doc.get("byline", {}).get("original"),
    }

# =========================
# MAIN SCRAPER
# =========================
all_data = []

for page in tqdm(range(MAX_PAGES)):
    docs = fetch_page(page)

    if not docs:
        print("No more data, stopping...")
        break

    for doc in docs:
        all_data.append(parse(doc))

    time.sleep(1)

# =========================
# DATAFRAME
# =========================
df = pd.DataFrame(all_data)

df.drop_duplicates(subset=["url"], inplace=True)

print("\nTOTAL ARTICLES:", len(df))
print(df.head())

# =========================
# SAVE
# =========================
df.to_csv("nyt_data.csv", index=False)

print("\nSaved → nyt_data.csv")
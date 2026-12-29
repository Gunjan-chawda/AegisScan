# D:\AegisScan\advance\cve_lookup.py

import requests
import os

API_KEY = os.getenv("VULNERS_API_KEY") 
HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "AegisScan Python Scanner",
    "X-Api-Key": API_KEY
}

def search_cve(service_name, version):
    if not API_KEY:
        return [{"id": "API Key Error", "title": "VULNERS_API_KEY environment variable not set.", "cvss": 0}]

    query = f"{service_name} {version}".strip()
    url = "https://vulners.com/api/v3/search/lucene/"
    data = {"query": query, "apiKey": API_KEY}

    try:
        response = requests.post(url, json=data, headers=HEADERS)
        response.raise_for_status()
        results = response.json()
        cve_list = []
        if results.get("result") == "OK":
            for doc in results.get("data", {}).get("documents", []):
                if doc.get("type") == "cve":
                    cvss_score = doc.get("cvss", {}).get('score', 0.0)
                    cve_list.append({
                        "id": doc.get("id"),
                        "title": doc.get("title"),
                        "cvss": float(cvss_score)
                    })
            cve_list.sort(key=lambda x: x['cvss'], reverse=True)
            return cve_list[:5]
        return []
    except Exception as e:
        return [{"id": "Error", "title": str(e), "cvss": 0}]
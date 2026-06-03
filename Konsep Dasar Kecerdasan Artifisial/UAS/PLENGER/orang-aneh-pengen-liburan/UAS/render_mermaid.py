import base64
import urllib.request
import os

mermaid_code = """flowchart TD
    classDef startEnd fill:#1e1e1e,stroke:#fff,stroke-width:2px,color:#fff;
    classDef io fill:#17365c,stroke:#fff,stroke-width:1px,color:#fff;
    classDef process fill:#2d5b8e,stroke:#fff,stroke-width:1px,color:#fff;
    classDef decision fill:#c00000,stroke:#fff,stroke-width:1px,color:#fff;
    Start([START]):::startEnd --> Input[/"USER INPUT"/]:::io
    Input --> Hotel[/"Fetch Hotel Data (API)"/]:::io
    Hotel --> Kalkulasi["Hash Indexing & Weighted Scoring"]:::process
    Kalkulasi --> Filter{"Sesuai<br/>Budget?"}:::decision
    Filter -- "Tidak" --> Eliminasi["Eliminasi"]:::process
    Filter -- "Ya" --> Destinasi["Seleksi Destinasi Utama"]:::process
    Eliminasi --> Destinasi
    Destinasi --> Trans["Tentukan Transportasi"]:::process
    Trans --> POI[/"Fetch POI (API)"/]:::io
    POI --> AI["Beam Search (Penyusunan Itinerary)"]:::process
    AI --> Cosine["Cosine Similarity (Cari Alternatif)"]:::process
    Cosine --> Out[/"OUTPUT Hasil Rekomendasi"/]:::io
    Out --> End([END]):::startEnd
"""

encoded = base64.urlsafe_b64encode(mermaid_code.encode('utf-8')).decode('utf-8')
# mermaid.ink uses base64 directly
url = f"https://mermaid.ink/img/{encoded}?bgColor=ffffff"

print("Fetching from:", url)

req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as response:
        with open(r'c:\Users\Hype\.gemini\antigravity\brain\d7327623-9a2d-4f00-8875-562220289ad3\flowchart_pipeline.png', 'wb') as f:
            f.write(response.read())
    print("Success")
except Exception as e:
    print("Error:", e)

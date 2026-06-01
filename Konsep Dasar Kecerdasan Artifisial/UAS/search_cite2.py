import urllib.request, json, urllib.parse

def search(query, limit=8):
    url = 'https://api.crossref.org/works?query=' + urllib.parse.quote(query) + '&filter=from-pub-date:2021,until-pub-date:2026&select=title,author,issued,DOI,container-title,volume,issue,page&rows=' + str(limit)
    req = urllib.request.Request(url, headers={'User-Agent': 'mailto:test@example.com'})
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            data = json.loads(response.read().decode())
            for i, item in enumerate(data['message']['items']):
                title = item.get('title', [''])[0]
                authors = ', '.join([a.get('family', '') + ' ' + a.get('given', '') for a in item.get('author', [])])
                year = item.get('issued', {}).get('date-parts', [[None]])[0][0]
                doi = item.get('DOI', '')
                journal = item.get('container-title', [''])[0] if item.get('container-title') else 'No Journal'
                vol = item.get('volume', '')
                issue = item.get('issue', '')
                page = item.get('page', '')
                print(f"[{i+1}] {authors}")
                print(f"    \"{title}\"")
                print(f"    {journal}, Vol. {vol}, No. {issue}, pp. {page}, {year}")
                print(f"    DOI: https://doi.org/{doi}")
                print()
    except Exception as e:
        print(f"Error: {e}")

print("=== Search 1: Tourism recommender systems ===")
search('tourism recommender system travel planning')
print("\n=== Search 2: AI travel recommendation ===")
search('artificial intelligence travel recommendation tourism')
print("\n=== Search 3: Smart tourism recommender ===")
search('smart tourism recommender system survey')

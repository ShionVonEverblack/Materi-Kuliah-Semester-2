import urllib.request, json, urllib.parse

def search(query, limit=5):
    url = 'https://api.crossref.org/works?query=' + urllib.parse.quote(query) + '&filter=from-pub-date:2021,until-pub-date:2024&select=title,author,issued,DOI,container-title,volume,issue,page&rows=' + str(limit)
    req = urllib.request.Request(url, headers={'User-Agent': 'mailto:test@example.com'})
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            for item in data['message']['items']:
                title = item.get('title', [''])[0]
                authors = ', '.join([a.get('family', '') + ' ' + a.get('given', '') for a in item.get('author', [])])
                year = item.get('issued', {}).get('date-parts', [[None]])[0][0]
                doi = item.get('DOI', '')
                journal = item.get('container-title', [''])[0] if item.get('container-title') else 'No Journal'
                print(f'- {authors}. "{title}". {journal}. {year}. DOI: https://doi.org/{doi}')
    except Exception as e:
        print(f"Error: {e}")

print('--- Haversine ---')
search('Haversine formula location based service')
print('--- Beam Search ---')
search('Beam search algorithm optimization strategy')
print('--- Hash Indexing ---')
search('Hash indexing data structure optimization learned index')
print('--- Driving distance vs Haversine ---')
search('driving distance vs Haversine straight line distance estimation')

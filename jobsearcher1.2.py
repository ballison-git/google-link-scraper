import csv
from googleapiclient.discovery import build

# --------------------------
# CONFIGURATION
# --------------------------
API_KEY = 'replace_your_key'       # Replace with your API Key
CSE_ID = 'replace_your_id'  # Replace with your Custom Search Engine ID

# Keywords for search
keywords = "graduate data scientist programme 2026 London"  # Example: can be dynamically set

# Output CSV file
output_csv = "job_listings.csv"

# --------------------------
# FUNCTION TO SEARCH GOOGLE
# --------------------------
def google_search(query, api_key, cse_id, num=30):
    service = build("customsearch", "v1", developerKey=api_key)
    results = []

    # Google CSE returns max 10 results per request, so we may need to paginate
    for start in range(1, num+1, 10):
        res = service.cse().list(q=query, cx=cse_id, start=start).execute()
        if 'items' not in res:
            break
        for item in res['items']:
            result = {
                'role_title': item.get('title'),
                'url': item.get('link'),
                'company_name': extract_company_name(item.get('title'))
            }
            results.append(result)
        if len(results) >= num:
            break
    return results[:num]

# --------------------------
# FUNCTION TO EXTRACT COMPANY NAME (simple heuristic)
# --------------------------
def extract_company_name(title):
    # A simple way: assume company name is after '-' or 'at'
    if '-' in title:
        parts = title.split('-')
        return parts[-1].strip()
    elif ' at ' in title.lower():
        parts = title.lower().split(' at ')
        return parts[-1].title().strip()
    else:
        return "Unknown"

# --------------------------
# MAIN SCRIPT
# --------------------------
def main():
    results = google_search(keywords, API_KEY, CSE_ID, num=30)

    # Write to CSV
    with open(output_csv, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=['role_title', 'company_name', 'url'])
        writer.writeheader()
        for item in results:
            writer.writerow(item)

    print(f"Saved {len(results)} job listings to {output_csv}")

if __name__ == "__main__":
    main()

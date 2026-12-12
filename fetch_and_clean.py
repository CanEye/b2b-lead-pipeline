import csv

import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url, timeout=10)
response.raise_for_status()
raw_users = response.json()

clean_leads = []
for user in raw_users:
    website = user["website"].strip()
    if not website.startswith(("http://", "https://")):
        website = "https://" + website
    lead = {
        "name": user["name"].strip(),
        "website": website,
        "company_name": user["company"]["name"].strip(),
        "email": user["email"].lower().strip(),
        "city": user["address"]["city"].strip()
    }
    clean_leads.append(lead)

with open("clean_leads.csv", mode="w", newline="", encoding="utf-8") as file:
    columns = ["name", "website", "company_name", "email", "city"]
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(clean_leads)





        









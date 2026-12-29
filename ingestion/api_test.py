import requests

url = "https://data.bioontology.org/ontologies"
import os
API_KEY = os.environ["BIOPORTAL_API_KEY"]
headers = {"Authorization": f"apikey token={API_KEY}"}
resp = requests.get(url, headers=headers)
data = resp.json()

print(data[0])

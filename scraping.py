import requests
from bs4 import BeautifulSoup

url = input("Enter url:")

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

jobs = soup.find_all("td")

print("Infopark Jobs\n")

for job in jobs:
    text = job.get_text(strip=True)

    if text:
        print(text)

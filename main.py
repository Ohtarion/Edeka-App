from bs4 import BeautifulSoup
import requests

url = "https://vscode.dev/github/Ohtarion/Edeka-App/blob/main/Untitled-1.html"
html = requests.get(url).text

soup = BeautifulSoup(html, "html.parser")

headline = soup.find("h1").text

print(headline)

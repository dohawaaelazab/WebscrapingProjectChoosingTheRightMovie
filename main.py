import urllib3
from bs4 import BeautifulSoup
import requests

#Fetch the webpage
url="https://books.toscrape.com/"
response=requests.get(url)
# print(response.status_code) #200 means ok
# print(response.text[:500]) #print first 500 characters of HTML

#parse HTML with BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

#extract Information
# print("title: "+soup.title.text.strip())   #get the title

# for link in soup.find_all("a"):
    # print(link.get("href"))

# for p in soup.find_all("p"):
    # print(p.text)

#find specific elements
div= soup.find("div", class_="col-sm-8 col-md-9")        #by class
# print(div)

promotions=soup.find(id="promotions_left")
print(promotions.text)

# to clean use .stip() or .replace()
""""
Main Goals of the project
1.find the right genre (1) scrape and display list of all the genres (2) prompt nad vlaidate users input (3) go to the choosen genre's page
2.print the first ten books name, price
"""


import requests
from bs4 import BeautifulSoup

url= "https://books.toscrape.com/catalogue/category/books_1/index.html"
response=requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

main_list= soup.find("ul",class_="nav nav-list")
# print(main_list)

main_list2= main_list.find("ul")
# print(main_list)

genres=[]
for i in main_list2.find_all("li"):
    genres.append(i.find("a").text.strip()  )

#Main Output
print("Welcome to the Ultimate Book Finder !!")
print("These are all the available genres: ")
for genre in genres[:-1]:
    print(genre+", ", end="")
print(genres[-1])
genre=input(("Please select your desired genre: ")).capitalize()
while genre not in genres:
    genre = input(("Please select your desired genre: "))


for i in main_list2.find_all("li"):
    if i.find("a").text.strip()== genre:
        url2=i.find("a").get("href")
        url2 = "https://books.toscrape.com/catalogue/category" + url2[2:]
        break
response2=requests.get(url2)
soup = BeautifulSoup(response2.text, "html.parser")

books=soup.find_all("li",class_="col-xs-6 col-sm-4 col-md-3 col-lg-3")[:10]
for book in books:
    print(book.find("h3").text.strip()+"    "+book.find("p",class_="price_color").text.strip())
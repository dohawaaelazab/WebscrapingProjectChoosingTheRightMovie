""""
Main Goals of the project
1.find the right genre (1) scrape and display list of all the genres (2) prompt nad vlaidate users input (3) go to the choosen genre's page
2.print the first ten books name, price
3.show only available ones
"""


import requests
from bs4 import BeautifulSoup

url= "https://books.toscrape.com/catalogue/category/books_1/index.html"
response=requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
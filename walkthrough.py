# this is a step by step follow up with a web scraping with python course on youtube
# link: https://www.youtube.com/watch?v=XVv6mJpFOb0

import lxml
from bs4 import BeautifulSoup # to pretify html

with open("./codesnippets/Python Web Scraping/01 - Scraping Basics/home.html","r") as html_file :
    content = html_file.read()
    soup = BeautifulSoup(content, "lxml")
    # print(soup.prettify()) # to print it all
    tags = soup.find("h5")  # prints only the first element
    courses= soup.find_all("h5") # prints all the elements in a list
    courses = [i.text for i in courses]

    course_cards= soup.find_all("div",class_="card")
    for course in course_cards:
        course_name = course.h5.text
        course_price= course.a.text.split()[-1]
        # print(f"{course_name} costs {course_price}")

import requests
html_text=requests.get("https://www.timesjobs.com/job-search?keywords=%22python%22%2C&location=&experience=&refreshed=true").text
soup2=BeautifulSoup(html_text,"lxml")
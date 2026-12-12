import requests
from bs4 import BeautifulSoup

response = requests.get("https://thealibigdeli.ir/courses/")
soup = BeautifulSoup(response.content , 'html.parser')
href_links = soup.find_all('a')



for link in href_links :

    with open("links.txt" , "a" , encoding="utf-8") as f:
        print(link.get_text() , link.get('href'))
        f.write(f"{link.get_text()} , {link.get('href')} \n")
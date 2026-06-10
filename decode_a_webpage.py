# import requests
# from bs4 import BeautifulSoup

# url = "https://www.nytimes.com/"
# r = requests.get(url)
# r_html = r.text

# import requests
# from bs4 import BeautifulSoup

# url = "https://quotes.toscrape.com/"
# r = requests.get(url)
# r_html = r.text
# print(r.status_code)
# print(len(r_html))

# soup = BeautifulSoup(r_html, "html.parser")
# headings = soup.find_all('span', class_='text')
# tags = soup.find_all(class_='tags')
# # for i in range(len(tags)):
# #   print((" ").join(tags[i].get_text()).strip())

# authors = soup.find_all('small', class_='author')
# # for author in authors:
# #   print(author.get_text())
# # for tag in tags:
# #   print(tag.get_text())
# # for heading in headings:
# #   print(heading.get_text())
# for i in range(len(authors)):
#   print(authors[i].get_text().strip())
#   print("-----------------------------")
#   print(headings[i].get_text().strip())
#   # print((" ").join(tags[i]).get_text())
#   print("------------")
#   print(("").join(tags[i].get_text()).strip())
#   print()


# import requests
# from bs4 import BeautifulSoup

# def get_request(url):
#   r = requests.get(url)
#   print(r.status_code)
#   print(len(r.text))
#   r_html = r.text

#   soup = BeautifulSoup(r_html, 'html.parser')
#   headings = soup.find_all('span', class_="text")
#   for heading in headings:
#     print(f"Heading: {heading.get_text().strip()}")

# def main():
#   url = 'https://quotes.toscrape.com/'
#   get_request(url)

# if __name__ == '__main__':
#   main()

import requests
from bs4 import BeautifulSoup

def get_request():
  url = "https://quotes.toscrape.com/"
  r = requests.get(url)
  print(f"Request status: {r.status_code}")
  print(f"200 means successful!")
  r_html = r.text
  return r_html

def get_required_content(request_content):
  span = BeautifulSoup(request_content, 'html.parser') # html.parser -> a bit slow, # lxml -> very fast 
  required_content = span.find_all('span', class_='text')
  if len(required_content) > 0:
    for content in required_content:
      print(f"Heading: {content.get_text().strip()}")
  else:
    print(f"Required content not found!")

def main():
  requested_content = get_request()
  get_required_content(requested_content)

if __name__ == '__main__':
  main()




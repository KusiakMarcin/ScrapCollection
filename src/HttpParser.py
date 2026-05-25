import json
import requests
import pandas as pd
from bs4 import BeautifulSoup


class HttpParser:

    """Object holds dictionary containing href for scraper and means for updating and searching
    for links existing on web page.


    """

    def __init__(self, linkJSON ="links.json"):
        self.Links = {}
        self.linkJSON = linkJSON
        self.session = requests.Session()

        with open(linkJSON,mode="r",encoding='utf-8') as LinksFile:
            self.Links = json.load(LinksFile)

    def get_page_content(self, url):
        """Return HTML content from URL"""
        page = self.session.get(url)
        return page.text

    def get_links(self,linkGroup):
        """Return list of links from given group of links"""
        return self.Links[linkGroup]

    def get_link(self,link):
        """Return link from given dict key"""
        return self.Links[link]

    def update_link(self,link_tag :str,content:str, linkJSON ="links.json"):
        with open(linkJSON,mode="rw",encoding='utf-8') as LinksFile:
            self.Links[link_tag] = content
            js = json.dumps(self.Links)
            LinksFile.write(js)




    def some(self):
        with open(self.linkJSON, mode="r", encoding='utf-8') as LinksFile:
            s = json.load(LinksFile)
            a = s["GPW"]
            print(a, type(a))





if __name__ == "__main__":

    parser = HttpParser()

    print(parser.get_link("GPW")["Gpw-Root"])
    print(parser.get_page_content(parser.get_link("GPW")["Gpw-Root"]))






 # session.headers.update(headers)
    # r = session.get(parser.get_link("GPW")["Gpw-Stocks"])
    # print(r.url, r.status_code)
    # print(r.text)
    # beautifulSoup = BeautifulSoup(r.text, 'html.parser')
    # somesht = beautifulSoup.find_all('a',"linknb xls")
    # url = somesht[0]['href']
    # print(somesht[0])

    # parser.some()






    #print(session.cookies)


    # soup = BeautifulSoup(r.text, 'html.parser')
    # print(soup.find_all('tbody'))








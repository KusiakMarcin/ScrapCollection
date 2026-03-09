
import requests
from html.parser import HTMLParser


class MyHTMLParser(HTMLParser):
    def __init__(self, link):
        HTMLParser.__init__(self)
        self.link = link

    def getHTML(self):
        r = requests.get(self.link)
    def handle_starttag(self, tag, attrs):
        print("Encountered a start tag:", tag)

    def handle_endtag(self, tag):
        print("Encountered an end tag :", tag)

    def handle_data(self, data):
        print("Encountered some data  :", data)

if __name__ == "__main__":
    parser = MyHTMLParser()
    parser.feed('<a></a>')

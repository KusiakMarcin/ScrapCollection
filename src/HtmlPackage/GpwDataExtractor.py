from bs4 import BeautifulSoup
from HtmlParser import HtmlParser
import re


class GpwDataExtractor:

    def __init__(self):
        self.parser = HtmlParser()


    def Gpw_link_update(self):

        Gpw_hyperlinks = self.parser.get_links("GPW")
        return Gpw_hyperlinks
    def Gpw_find_hyperlinks(self):

        soup = BeautifulSoup(self.parser.get_page_content(self.parser.get_links("GPW")["Gpw-Root"]),"html.parser")
        l = []
        for tag in soup.find_all(re.compile("")):
            l.append(tag)
        return l






if __name__ == "__main__":
    a = GpwDataExtractor()
    print(a.Gpw_find_hyperlinks())

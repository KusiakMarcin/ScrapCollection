import json
import requests



class HtmlParser:

    """Object holds dictionary containing href for scraper and means to maintain hyperlink repository.
        Repository is stored inside json and provides easy access

    """

    def __init__(self, linkJSON ="links.json"):
        self.Links = {}
        self.linkJSON = linkJSON
        self.session = requests.Session() #hook used to obtain page content

        with open(linkJSON,mode="r",encoding='utf-8') as LinksFile:
            self.Links = json.load(LinksFile)

    def get_page_content(self, url):
        """Return HTML content from URL"""
        page = self.session.get(url)
        return page.text

    def get_links(self,linkGroup) -> dict[str,str]:
        """Return list of links from given group of links"""
        return self.Links[linkGroup]

    def get_link(self,link) -> str:
        """Return link from given dict key"""
        return self.Links[link]

    def update_link(self, link_tag :str, content:str, link_json ="links.json"):
        with open(link_json, mode="w+", encoding='utf-8') as LinksFile:
            self.Links[link_tag] = content
            js = json.dumps(self.Links)
            LinksFile.write(js)












if __name__ == "__main__":

    parser = HtmlParser()

    print(parser.get_link("GPW")["Gpw-Root"])
    print(parser.get_page_content(parser.get_link("GPW")["Gpw-Root"]))

    parser.update_link("Google", "https://google.com")

    print(parser.get_link("GPW"))























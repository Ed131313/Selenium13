from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.common.keys import Keys

class YoutubePage(BasePage):
    SEARCH_BOX = (By.NAME, "search_query")

    def load(self):
          self.driver.get("https://www.youtube.com")

    def search(self, term):
        search_box = self.find(self.SEARCH_BOX)        
        search_box.clear()                           
        search_box.send_keys(term)       
        search_box.send_keys(Keys.ENTER)   
   
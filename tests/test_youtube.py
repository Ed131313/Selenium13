from pages.youtube_page import YoutubePage
import time

def test_youtube_search(driver):
    search_page = YoutubePage(driver)
    search_page.load()
    search_page.search("bmw m5 f90")
    time.sleep(2)
    assert "search_query" in driver.current_url


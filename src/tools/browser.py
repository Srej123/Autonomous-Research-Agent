from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

class BrowserTool:
    def __init__(self, headless=True):
        self.headless = headless
        self.driver = self._setup_driver()

    def _setup_driver(self):
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        service = Service(ChromeDriverManager().install())
        return webdriver.Chrome(service=service, options=chrome_options)

    def scrape_page(self, url):
        try:
            self.driver.get(url)
            time.sleep(2)  # Wait for content to load
            
            # Extract main content - this can be improved with more specific selectors
            body = self.driver.find_element(By.TAG_NAME, "body").text
            return body
        except Exception as e:
            return f"Error scraping {url}: {str(e)}"

    def close(self):
        self.driver.quit()

    def __del__(self):
        try:
            self.close()
        except:
            pass

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def get_gem_price(search_term):
    """
    Scrapes GeM portal for a search term.
    Note: GeM is dynamic; this is a simplified example.
    """
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    
    try:
        url = f"https://mkp.gem.gov.in/search?q={search_term}"
        driver.get(url)
        
        # Attempt to find the first price (CSS selectors need maintenance)
        # This selector is hypothetical and needs adjustment based on live GeM HTML
        price_element = driver.find_element(By.CSS_SELECTOR, ".variant-price .m-w")
        price_text = price_element.text.replace("₹", "").strip()
        
        return float(price_text.replace(",", ""))
    except Exception:
        return None
    finally:
        driver.quit()
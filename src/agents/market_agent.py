from src.tools.selenium_bot import get_gem_price
from src.utils.prompt_templates import MARKET_SEARCH_PROMPT
from langchain_google_genai import ChatGoogleGenerativeAI
from src.utils.logger import logger

class MarketAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

    def fetch_market_price(self, state):
        """
        Node function: Fetches live price if CPWD rate is missing.
        """
        intervention = state['current_intervention']
        material_desc = state.get('spec_data', intervention['material'])
        
        logger.info(f"MarketAgent: Searching GeM for {material_desc}")
        
        # 1. Generate Search Term
        prompt = MARKET_SEARCH_PROMPT.format(material_desc=material_desc)
        search_term = self.llm.invoke(prompt).content.strip().replace('"', '')
        
        # 2. Call Selenium Tool
        price = get_gem_price(search_term)
        
        if price:
            logger.info(f"MarketAgent: Found price ₹{price}")
            return {"market_rate": price, "rate_source": "GeM (Live)"}
        else:
            logger.warning("MarketAgent: No price found.")
            return {"market_rate": 0.0, "rate_source": "Not Found"}
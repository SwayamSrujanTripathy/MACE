import os
import json
from llama_parse import LlamaParse
from dotenv import load_dotenv
from src.utils.logger import logger

load_dotenv()

class OCREngine:
    def __init__(self):
        self.api_key = os.getenv("LLAMA_CLOUD_API_KEY")
        if not self.api_key:
            logger.warning("LLAMA_CLOUD_API_KEY missing. OCR will fail.")

    def parse_report(self, pdf_path):
        """
        Parses a PDF and returns structured text/markdown.
        Optimized for tables in Audit Reports.
        """
        logger.info(f"Starting OCR for {pdf_path}...")
        
        try:
            parser = LlamaParse(
                api_key=self.api_key,
                result_type="markdown",  # Markdown is better for preserving table structure
                verbose=True
            )
            
            documents = parser.load_data(pdf_path)
            
            # Combine all pages
            full_text = "\n\n".join([doc.text for doc in documents])
            logger.info("OCR Extraction successful.")
            return full_text
            
        except Exception as e:
            logger.error(f"OCR Failed: {e}")
            return None

    def extract_interventions_from_text(self, text):
        """
        Uses Gemini to parse the raw Markdown into JSON list of interventions.
        (Simple implementation - in prod this would be an Agent)
        """
        # Placeholder for the Logic:
        # 1. Send text to LLM
        # 2. Ask for JSON output
        # 3. Return List[Dict]
        pass
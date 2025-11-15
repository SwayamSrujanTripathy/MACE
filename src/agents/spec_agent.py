from src.database.vector_store import VectorStoreManager
from src.utils.prompt_templates import SPEC_RETRIEVAL_PROMPT
from langchain_google_genai import ChatGoogleGenerativeAI
from src.utils.logger import logger

class SpecAgent:
    def __init__(self):
        self.vector_db = VectorStoreManager()
        self.llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

    def retrieve_specs(self, state):
        """
        Node function: Adds 'spec_data' to the state.
        """
        intervention = state['current_intervention']
        logger.info(f"SpecAgent: Retrieving specs for {intervention['name']}")
        
        # 1. Retrieve from Vector DB
        context = self.vector_db.search_specs(intervention['name'])
        
        # 2. Synthesize with LLM
        prompt = SPEC_RETRIEVAL_PROMPT.format(
            intervention=intervention['name'],
            context=context
        )
        response = self.llm.invoke(prompt)
        
        # Update State
        return {"spec_data": response.content, "raw_context": context}
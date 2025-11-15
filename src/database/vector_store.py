import os
from pinecone import Pinecone
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Pinecone as LangChainPinecone
from dotenv import load_dotenv
from src.utils.logger import logger

load_dotenv()

class VectorStoreManager:
    def __init__(self, index_name="mace-irc-standards"):
        self.api_key = os.getenv("PINECONE_API_KEY")
        self.index_name = index_name
        self.embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        
        if self.api_key:
            self.pc = Pinecone(api_key=self.api_key)
            self.vector_store = self._init_store()
        else:
            logger.warning("PINECONE_API_KEY missing. Vector Search disabled.")
            self.vector_store = None

    def _init_store(self):
        """Initializes the LangChain wrapper for Pinecone."""
        try:
            # Check if index exists
            existing_indexes = [i.name for i in self.pc.list_indexes()]
            if self.index_name not in existing_indexes:
                logger.warning(f"Index {self.index_name} does not exist in Pinecone.")
                return None
                
            return LangChainPinecone.from_existing_index(
                index_name=self.index_name,
                embedding=self.embeddings
            )
        except Exception as e:
            logger.error(f"Vector Store Init Error: {e}")
            return None

    def search_specs(self, query, k=2):
        """Returns relevant IRC clauses for a query."""
        if not self.vector_store:
            return "Vector Store unavailable. Using default specs."
            
        docs = self.vector_store.similarity_search(query, k=k)
        return "\n".join([d.page_content for d in docs])
from langchain_google_genai import ChatGoogleGenerativeAI
from src.database.db_connectors import execute_query, fetch_dataframe
from src.tools.sandbox import execute_safe_math
import os

llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=os.getenv("GOOGLE_API_KEY"))

def get_calculation(intervention_type, params):
    """
    Checks cache first. If miss, generates code, saves it, runs it.
    """
    tool_id = f"calc_{intervention_type.replace(' ', '_').lower()}"
    
    # 1. Check Cache
    cached = fetch_dataframe(f"SELECT code FROM tool_cache WHERE tool_id = '{tool_id}'")
    
    if not cached.empty:
        code = cached.iloc[0]['code']
        print(f"⚡ Cache Hit: {tool_id}")
    else:
        print(f"🐢 Cache Miss: Generating code for {intervention_type}")
        prompt = f"""
        Write a Python function to calculate material quantity for: {intervention_type}.
        Input params: {params.keys()}.
        Return a dictionary with 'quantity' and 'unit'.
        Use 'math' library if needed. ONLY output the code.
        """
        response = llm.invoke(prompt)
        code = response.content.replace("```python", "").replace("```", "")
        
        # Save to Cache
        q = "INSERT INTO tool_cache (tool_id, code) VALUES (:id, :code)"
        execute_query(q, {"id": tool_id, "code": code})
        
    # 2. Execute
    return execute_safe_math(code, params)
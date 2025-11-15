SPEC_RETRIEVAL_PROMPT = """
You are an expert in Indian Roads Congress (IRC) standards.
Based on the user's intervention: "{intervention}", 
and the following retrieved context from IRC codes:
{context}

Identify the standard material specifications (e.g., dimensions, material grade, thickness). 
Return a concise summary.
"""

CODE_GEN_PROMPT = """
You are a Python expert. Write a function to calculate material quantity for: {intervention}.
Context/Specs: {specs}
Input parameters available: {params}

Requirements:
1. Use the 'math' library if needed.
2. Return a dictionary: {{"quantity": float, "unit": str, "material_type": str}}
3. OUTPUT ONLY THE PYTHON CODE. No markdown, no explanations.
"""

MARKET_SEARCH_PROMPT = """
Convert the following engineering material description into a precise search query for the GeM (Government e-Marketplace) portal.
Description: {material_desc}
Output only the search query string (e.g., "Retro reflective sheeting type IV").
"""
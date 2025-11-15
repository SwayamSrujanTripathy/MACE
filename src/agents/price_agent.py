from src.database.db_connectors import fetch_dataframe

def lookup_rate(material_name):
    """Fuzzy match (simple ILIKE) in DB."""
    query = f"SELECT * FROM material_rates WHERE description ILIKE '%%{material_name}%%' LIMIT 1"
    df = fetch_dataframe(query)
    
    if not df.empty:
        return df.iloc[0].to_dict()
    return None
from src.agents.calculator import get_calculation
from src.agents.price_agent import lookup_rate
from src.tools.selenium_bot import get_gem_price

def process_intervention(intervention):
    """
    Orchestrates the workflow for a SINGLE line item.
    """
    result = {
        "item": intervention['name'],
        "status": "Processed"
    }
    
    # 1. Calculate Quantity (Agent: Calculator)
    # Example params extracted from report
    params = {"length": intervention.get('length', 10), "width": intervention.get('width', 1)} 
    qty_data = get_calculation(intervention['name'], params)
    
    result['quantity'] = qty_data.get('quantity', 0)
    result['unit'] = qty_data.get('unit', 'units')
    
    # 2. Get Price (Agent: SQL Price)
    rate_data = lookup_rate(intervention['material'])
    
    if rate_data:
        result['rate'] = rate_data['rate']
        result['source'] = "CPWD"
    else:
        # Fallback to Market Agent
        live_price = get_gem_price(intervention['material'])
        result['rate'] = live_price if live_price else 0
        result['source'] = "GeM (Live)" if live_price else "Not Found"
        
    # 3. Final Cost
    result['total_cost'] = result['quantity'] * result['rate']
    
    return result
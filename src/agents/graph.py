from typing import TypedDict, Dict, Any
from langgraph.graph import StateGraph, END

# Import Agent Classes (Nodes)
from src.agents.spec_agent import SpecAgent
from src.agents.market_agent import MarketAgent
from src.agents.calculator import get_calculation # Assuming this exists from previous steps
from src.agents.price_agent import lookup_rate    # Assuming this exists from previous steps

# Define State
class EstimateState(TypedDict):
    current_intervention: Dict[str, Any] # Input: {'name': 'Speed Hump', ...}
    spec_data: str                       # Output from SpecAgent
    quantity_data: Dict[str, Any]        # Output from Calculator
    final_rate: float                    # Output from Price/Market Agent
    rate_source: str
    total_cost: float

# Initialize Agent Wrappers
spec_agent = SpecAgent()
market_agent = MarketAgent()

# --- NODE FUNCTIONS ---

def spec_node(state: EstimateState):
    """Step 1: Get Specs"""
    return spec_agent.retrieve_specs(state)

def calculation_node(state: EstimateState):
    """Step 2: Calculate Quantity using Specs"""
    # Extract params from intervention + specs
    # For simplicity, we assume params are in 'current_intervention'
    params = {k:v for k,v in state['current_intervention'].items() if k not in ['name', 'material']}
    
    result = get_calculation(state['current_intervention']['name'], params)
    return {"quantity_data": result}

def pricing_node(state: EstimateState):
    """Step 3: Try CPWD DB, then fallback to Market"""
    material_name = state['current_intervention'].get('material', 'Generic')
    
    # Try SQL DB First
    cpwd_rate = lookup_rate(material_name)
    
    if cpwd_rate:
        return {
            "final_rate": float(cpwd_rate['rate']),
            "rate_source": "CPWD_AOR"
        }
    else:
        # Fallback Trigger (Logic handled in edge, but here we can just chain call)
        # In a complex graph, this would be a Conditional Edge.
        # For simplicity, we call Market Agent directly if CPWD fails here.
        market_data = market_agent.fetch_market_price(state)
        return {
            "final_rate": market_data['market_rate'],
            "rate_source": market_data['rate_source']
        }

def summary_node(state: EstimateState):
    """Step 4: Final Calculation"""
    qty = state['quantity_data'].get('quantity', 0)
    rate = state.get('final_rate', 0)
    total = qty * rate
    return {"total_cost": total}

# --- GRAPH DEFINITION ---

workflow = StateGraph(EstimateState)

# Add Nodes
workflow.add_node("get_specs", spec_node)
workflow.add_node("calculate_qty", calculation_node)
workflow.add_node("find_price", pricing_node)
workflow.add_node("summarize", summary_node)

# Add Edges (Linear Flow for this version)
workflow.set_entry_point("get_specs")
workflow.add_edge("get_specs", "calculate_qty")
workflow.add_edge("calculate_qty", "find_price")
workflow.add_edge("find_price", "summarize")
workflow.add_edge("summarize", END)

# Compile
app_graph = workflow.compile()
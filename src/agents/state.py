from typing import TypedDict, List, Dict, Any

class AgentState(TypedDict):
    user_request: str
    interventions: List[Dict] # List of extracted tasks
    current_task_index: int
    final_estimates: List[Dict]
    messages: List[str]
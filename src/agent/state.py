from typing import TypedDict, List, Dict, Any

class AgentState(TypedDict):
    task: str
    research_data: List[Dict[str, Any]]
    report_content: str
    revision_number: int
    next_step: str

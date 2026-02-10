from langgraph.graph import StateGraph, END
from langchain_core.messages import SystemMessage, HumanMessage
import json

from src.agent.state import AgentState
from src.utils.llm import get_llm
from src.tools.browser import BrowserTool
from src.tools.search import search_web

# Initialize LLM and Tools
llm = get_llm()
browser = BrowserTool(headless=True)

def research_node(state: AgentState):
    """
    Research the web for the task.
    """
    task = state['task']
    print(f"DEBUG: Researching task: {task}")
    
    # 1. Search for information
    search_results = search_web(task, max_results=3)
    
    new_data = []
    
    # 2. Scrape top results
    for result in search_results:
        if 'href' in result:
            url = result['href']
            print(f"DEBUG: Scraping URL: {url}")
            content = browser.scrape_page(url)
            new_data.append({
                "url": url,
                "title": result.get('title', 'No Title'),
                "content": content[:5000] # Limit content for context window
            })
            
    # Combine with existing data
    existing_data = state.get('research_data', [])
    updated_data = existing_data + new_data
    
    return {"research_data": updated_data}

def summarize_node(state: AgentState):
    """
    Summarize the gathered research into a report.
    """
    task = state['task']
    data = state['research_data']
    print("DEBUG: Summarizing research data...")
    
    context = ""
    for item in data:
        context += f"Source: {item['url']}\nTitle: {item['title']}\nContent: {item['content']}\n\n"
        
    prompt = f"""
    You are an expert researcher. detailed research report based on the following gathered information.
    
    Task: {task}
    
    Gathered Information:
    {context}
    
    Please write a comprehensive report in Markdown format. Include citations where appropriate.
    """
    
    messages = [
        SystemMessage(content="You are a helpful research assistant."),
        HumanMessage(content=prompt)
    ]
    
    response = llm.invoke(messages)
    
    return {"report_content": response.content}

def build_graph():
    workflow = StateGraph(AgentState)
    
    workflow.add_node("research", research_node)
    workflow.add_node("summarize", summarize_node)
    
    workflow.set_entry_point("research")
    
    workflow.add_edge("research", "summarize")
    workflow.add_edge("summarize", END)
    
    return workflow.compile()

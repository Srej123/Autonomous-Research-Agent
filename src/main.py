import argparse
import sys
import os

# Add src to python path to handle imports correctly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.agent.graph import build_graph

def main():
    parser = argparse.ArgumentParser(description="Autonomous Research Agent")
    parser.add_argument("--topic", type=str, required=True, help="The research topic")
    args = parser.parse_args()
    
    print(f"Starting research on: {args.topic}")
    
    graph = build_graph()
    
    initial_state = {
        "task": args.topic,
        "research_data": [],
        "report_content": "",
        "revision_number": 0,
        "next_step": "research"
    }
    
    result = graph.invoke(initial_state)
    
    print("\n--- Research Report ---\n")
    print(result['report_content'])
    
    # Save report
    os.makedirs("outputs", exist_ok=True)
    filename = f"outputs/report_{args.topic.replace(' ', '_')}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(result['report_content'])
    print(f"\nReport saved to: {filename}")

if __name__ == "__main__":
    main()

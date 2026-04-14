import sys
from src.crew import ResearchCrew


def print_result(result: dict) -> None:
    print(f"\n{'='*80}")
    print("RESEARCH COMPLETE")
    print(f"{'='*80}\n")
    print(f"Topic: {result['topic']}")
    print(f"Agents Involved: {result['agents_involved']}")
    print(f"Tasks Completed: {result['tasks_completed']}")
    print(f"\n{'='*80}")
    print("FINAL REPORT")
    print(f"{'='*80}\n")
    print(result['result'])


def main():
    print("="*80)
    print("MULTI-AGENT RESEARCH INTELLIGENCE SYSTEM")
    print("="*80)
    print("\nThis system demonstrates advanced multi-agent collaboration:")
    print("  * Research Coordinator: Plans and orchestrates the research")
    print("  * Data Researcher: Gathers factual information")
    print("  * Domain Analyst: Provides deep analytical insights")
    print("  * Quality Validator: Ensures accuracy and consistency")
    print("  * Synthesis Writer: Creates the final report")
    print("\nAgents collaborate sequentially, with each building on previous work.\n")
    
    if len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:])
    else:
        topic = input("Enter research topic: ").strip()
        if not topic:
            print("No topic provided. Using default.")
            topic = "Cloud computing vs on-premise infrastructure"
    
    process_choice = input("\nChoose process (1=Sequential, 2=Hierarchical) [1]: ").strip()
    
    print("\n[INFO] Initializing research crew...")
    crew = ResearchCrew(temperature=0.7, verbose=True)
    
    print(f"[INFO] Research topic: {topic}")
    print("[INFO] Agents are working... (this may take a few minutes)\n")
    
    try:
        if process_choice == "2":
            result = crew.hierarchical_research(topic)
        else:
            result = crew.research(topic)
        
        print_result(result)
        
    except KeyboardInterrupt:
        print("\n\nResearch interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nError during research: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()


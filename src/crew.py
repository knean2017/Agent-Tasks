from crewai import Crew, Process
from typing import Dict, Any
from src.agents import ResearchAgents
from src.tasks import ResearchTasks
from src.llm_config import OpenRouterLLM


class ResearchCrew:
    """Orchestrates the multi-agent research system"""
    
    def __init__(self, temperature: float = 0.7, verbose: bool = True):
        self.llm_config = OpenRouterLLM.create(temperature=temperature)
        self.agents = ResearchAgents(self.llm_config)
        self.verbose = verbose
    
    def research(self, topic: str) -> Dict[str, Any]:
        if not topic or not topic.strip():
            raise ValueError("Topic cannot be empty")
        
        tasks = ResearchTasks(self.agents)
        task_list = tasks.get_all_tasks(topic)
        
        crew = Crew(
            agents=self.agents.get_all_agents(),
            tasks=task_list,
            process=Process.sequential,
            verbose=self.verbose
        )
        
        print(f"\n{'='*80}")
        print(f"Starting Multi-Agent Research on: {topic}")
        print(f"{'='*80}\n")
        
        result = crew.kickoff()
        
        return {
            "topic": topic,
            "result": result,
            "agents_involved": len(self.agents.get_all_agents()),
            "tasks_completed": len(task_list)
        }
    
    def hierarchical_research(self, topic: str) -> Dict[str, Any]:
        if not topic or not topic.strip():
            raise ValueError("Topic cannot be empty")
        
        tasks = ResearchTasks(self.agents)
        task_list = tasks.get_all_tasks(topic)
        
        crew = Crew(
            agents=self.agents.get_all_agents(),
            tasks=task_list,
            process=Process.hierarchical,
            manager_llm=f"openrouter/{self.llm_config['model']}",
            verbose=self.verbose
        )
        
        print(f"\n{'='*80}")
        print(f"Starting Hierarchical Multi-Agent Research on: {topic}")
        print(f"{'='*80}\n")
        
        result = crew.kickoff()
        
        return {
            "topic": topic,
            "result": result,
            "agents_involved": len(self.agents.get_all_agents()),
            "tasks_completed": len(task_list),
            "process": "hierarchical"
        }


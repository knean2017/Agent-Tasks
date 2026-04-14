from crewai import Agent, Task, Crew, Process
from src.llm_config import OpenRouterLLM
from typing import Dict, Any


class ParallelResearchCrew:
    """Demonstrates parallel agent execution with specialized domains"""
    
    def __init__(self):
        self.llm_config = OpenRouterLLM.create(temperature=0.7)
    
    def create_specialized_agents(self) -> Dict[str, Agent]:
        return {
            "tech_expert": Agent(
                role="Technology Expert",
                goal="Research technical aspects, tools, and methodologies",
                backstory="You are a technology expert with deep understanding of software, systems, and technical trends.",
                verbose=True,
                allow_delegation=False,
                llm=f"openrouter/{self.llm_config['model']}"
            ),
            "business_expert": Agent(
                role="Business Analyst",
                goal="Research business impact, market dynamics, and economic factors",
                backstory="You are a business analyst specializing in market analysis and strategic planning.",
                verbose=True,
                allow_delegation=False,
                llm=f"openrouter/{self.llm_config['model']}"
            ),
            "social_expert": Agent(
                role="Social Impact Researcher",
                goal="Research societal implications, human factors, and ethical considerations",
                backstory="You are a social scientist focused on human behavior and societal change.",
                verbose=True,
                allow_delegation=False,
                llm=f"openrouter/{self.llm_config['model']}"
            ),
            "integrator": Agent(
                role="Integration Specialist",
                goal="Synthesize multi-perspective research into unified insights",
                backstory="You excel at finding connections across disciplines and creating holistic understanding.",
                verbose=True,
                allow_delegation=False,
                llm=f"openrouter/{self.llm_config['model']}"
            )
        }
    
    def multi_perspective_research(self, topic: str) -> Dict[str, Any]:
        agents = self.create_specialized_agents()
        
        tech_task = Task(
            description=f"Analyze '{topic}' from a technology perspective: tools, architectures, innovations, and technical challenges.",
            agent=agents["tech_expert"],
            expected_output="Technical analysis report"
        )
        
        business_task = Task(
            description=f"Analyze '{topic}' from a business perspective: market size, ROI, competitive landscape, and adoption trends.",
            agent=agents["business_expert"],
            expected_output="Business analysis report"
        )
        
        social_task = Task(
            description=f"Analyze '{topic}' from a social perspective: impact on people, ethical concerns, accessibility, and societal change.",
            agent=agents["social_expert"],
            expected_output="Social impact report"
        )
        
        integration_task = Task(
            description=f"""Integrate the three perspective reports on '{topic}' into a comprehensive analysis.
            
            Identify:
            - Common themes across perspectives
            - Conflicts or tensions between viewpoints
            - Opportunities at the intersection of domains
            - Holistic recommendations
            """,
            agent=agents["integrator"],
            expected_output="Integrated multi-perspective analysis",
            context=[tech_task, business_task, social_task]
        )
        
        crew = Crew(
            agents=list(agents.values()),
            tasks=[tech_task, business_task, social_task, integration_task],
            process=Process.sequential,
            verbose=True
        )
        
        print(f"\n{'='*80}")
        print(f"Multi-Perspective Analysis: {topic}")
        print(f"{'='*80}\n")
        
        result = crew.kickoff()
        
        return {
            "topic": topic,
            "perspectives": ["technical", "business", "social"],
            "result": result
        }


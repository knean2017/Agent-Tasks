from crewai import Agent
from typing import List, Dict, Any


class ResearchAgents:
    """Factory class for creating specialized research agents"""
    
    def __init__(self, llm_config: Dict[str, Any]):
        self.llm_config = llm_config
    
    def create_research_coordinator(self) -> Agent:
        return Agent(
            role="Research Coordinator",
            goal="Orchestrate the research process by delegating tasks to specialized agents and ensuring comprehensive analysis",
            backstory="""You are a senior research coordinator with decades of experience managing 
            complex research projects. You excel at breaking down broad questions into focused 
            research tasks, delegating to specialists, and synthesizing their findings into 
            coherent insights. You understand the strengths of each team member and assign 
            work strategically.""",
            verbose=True,
            allow_delegation=True,
            llm=f"openrouter/{self.llm_config['model']}"
        )
    
    def create_data_researcher(self) -> Agent:
        return Agent(
            role="Data Researcher",
            goal="Gather factual information, statistics, and empirical data from reliable sources",
            backstory="""You are a meticulous data researcher with expertise in information 
            retrieval and source evaluation. You know how to find credible data, distinguish 
            between primary and secondary sources, and identify the most relevant statistics. 
            You always cite your sources and note the recency of data.""",
            verbose=True,
            allow_delegation=False,
            llm=f"openrouter/{self.llm_config['model']}"
        )
    
    def create_domain_analyst(self) -> Agent:
        return Agent(
            role="Domain Analyst",
            goal="Provide deep analytical insights and identify patterns, trends, and implications",
            backstory="""You are a strategic analyst with cross-domain expertise. You excel at 
            connecting dots that others miss, identifying underlying patterns, and understanding 
            broader implications. You think critically about causation vs correlation and 
            challenge assumptions. Your analyses are both rigorous and insightful.""",
            verbose=True,
            allow_delegation=False,
            llm=f"openrouter/{self.llm_config['model']}"
        )
    
    def create_quality_validator(self) -> Agent:
        return Agent(
            role="Quality Validator",
            goal="Verify accuracy, check for logical consistency, and identify gaps or biases in research",
            backstory="""You are a critical validator with a keen eye for detail and logical 
            inconsistencies. You've spent years in peer review and quality assurance. You 
            question claims that lack evidence, spot circular reasoning, and identify confirmation 
            bias. Your feedback is constructive but uncompromising on quality standards.""",
            verbose=True,
            allow_delegation=False,
            llm=f"openrouter/{self.llm_config['model']}"
        )
    
    def create_synthesis_writer(self) -> Agent:
        return Agent(
            role="Synthesis Writer",
            goal="Transform research findings into clear, well-structured, and actionable reports",
            backstory="""You are an accomplished writer who specializes in translating complex 
            research into accessible insights. You understand narrative structure, know how to 
            highlight key findings, and can adjust your writing for different audiences. You 
            balance thoroughness with clarity, ensuring nothing important is lost but everything 
            is understandable.""",
            verbose=True,
            allow_delegation=False,
            llm=f"openrouter/{self.llm_config['model']}"
        )
    
    def get_all_agents(self) -> List[Agent]:
        return [
            self.create_research_coordinator(),
            self.create_data_researcher(),
            self.create_domain_analyst(),
            self.create_quality_validator(),
            self.create_synthesis_writer()
        ]


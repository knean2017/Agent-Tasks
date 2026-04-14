from crewai import Task
from typing import List
from src.agents import ResearchAgents


class ResearchTasks:
    """Factory class for creating research tasks with clear dependencies"""
    
    def __init__(self, agents: ResearchAgents):
        self.coordinator = agents.create_research_coordinator()
        self.data_researcher = agents.create_data_researcher()
        self.domain_analyst = agents.create_domain_analyst()
        self.quality_validator = agents.create_quality_validator()
        self.synthesis_writer = agents.create_synthesis_writer()
    
    def create_planning_task(self, topic: str) -> Task:
        return Task(
            description=f"""Analyze the research topic: '{topic}'
            
            Break down this topic into:
            1. Key questions that need answering
            2. Types of data required (quantitative, qualitative, historical)
            3. Potential challenges or gaps in available information
            4. Success criteria for the research
            
            Create a research plan that guides the team.""",
            agent=self.coordinator,
            expected_output="A structured research plan with clear objectives and approach"
        )
    
    def create_data_gathering_task(self, topic: str) -> Task:
        return Task(
            description=f"""Gather comprehensive data about: '{topic}'
            
            Focus on:
            - Recent statistics and trends (last 2-3 years)
            - Historical context and evolution
            - Key players, organizations, or entities involved
            - Quantitative metrics and benchmarks
            - Credible sources and citations
            
            Organize findings by category and note source quality.""",
            agent=self.data_researcher,
            expected_output="Detailed data compilation with sources and categorization"
        )
    
    def create_analysis_task(self, topic: str) -> Task:
        return Task(
            description=f"""Perform deep analysis of the gathered data about: '{topic}'
            
            Analyze:
            - Patterns and trends in the data
            - Cause-and-effect relationships
            - Implications and future projections
            - Interconnections with related domains
            - Counterintuitive insights or surprises
            
            Support all claims with evidence from the data.""",
            agent=self.domain_analyst,
            expected_output="Analytical report with insights, patterns, and implications",
            context=[self.create_data_gathering_task(topic)]
        )
    
    def create_validation_task(self, topic: str) -> Task:
        return Task(
            description=f"""Validate the research and analysis on: '{topic}'
            
            Check for:
            - Factual accuracy and source reliability
            - Logical consistency in arguments
            - Potential biases or gaps in coverage
            - Unsupported claims or overgeneralizations
            - Areas needing additional research
            
            Provide specific feedback on what's strong and what needs improvement.""",
            agent=self.quality_validator,
            expected_output="Validation report with identified issues and recommendations",
            context=[
                self.create_data_gathering_task(topic),
                self.create_analysis_task(topic)
            ]
        )
    
    def create_synthesis_task(self, topic: str) -> Task:
        return Task(
            description=f"""Create a comprehensive final report on: '{topic}'
            
            The report should:
            - Start with an executive summary
            - Present key findings clearly
            - Include supporting data and analysis
            - Address validated concerns from quality review
            - Provide actionable insights or recommendations
            - Conclude with implications and next steps
            
            Make it clear, well-structured, and valuable to decision-makers.""",
            agent=self.synthesis_writer,
            expected_output="Polished final research report with all sections",
            context=[
                self.create_data_gathering_task(topic),
                self.create_analysis_task(topic),
                self.create_validation_task(topic)
            ]
        )
    
    def get_all_tasks(self, topic: str) -> List[Task]:
        return [
            self.create_planning_task(topic),
            self.create_data_gathering_task(topic),
            self.create_analysis_task(topic),
            self.create_validation_task(topic),
            self.create_synthesis_task(topic)
        ]


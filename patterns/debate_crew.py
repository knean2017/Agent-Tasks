from crewai import Agent, Task, Crew, Process
from src.llm_config import OpenRouterLLM
from typing import List, Dict, Any


class DebateSimulationCrew:
    """Demonstrates adversarial collaboration where agents debate and refine ideas"""
    
    def __init__(self):
        self.llm_config = OpenRouterLLM.create(temperature=0.8)
    
    def simulate_debate(self, topic: str, proposition: str) -> Dict[str, Any]:
        proponent = Agent(
            role="Proposition Advocate",
            goal="Argue in favor of the proposition with evidence and logical reasoning",
            backstory="""You are a skilled debater who builds strong arguments supporting 
            the proposition. You use data, examples, and logical reasoning to make your case.""",
            verbose=True,
            allow_delegation=False,
            llm=f"openrouter/{self.llm_config['model']}"
        )
        
        opponent = Agent(
            role="Proposition Challenger",
            goal="Challenge the proposition by identifying flaws and presenting counter-arguments",
            backstory="""You are a critical thinker who questions assumptions and identifies 
            weaknesses in arguments. You present alternative perspectives and counter-evidence.""",
            verbose=True,
            allow_delegation=False,
            llm=f"openrouter/{self.llm_config['model']}"
        )
        
        moderator = Agent(
            role="Debate Moderator",
            goal="Facilitate constructive debate and synthesize balanced conclusions",
            backstory="""You are an impartial moderator who ensures productive discourse. 
            You identify valid points from both sides and help reach nuanced conclusions.""",
            verbose=True,
            allow_delegation=False,
            llm=f"openrouter/{self.llm_config['model']}"
        )
        
        opening_argument = Task(
            description=f"""Present opening argument for: '{proposition}'
            
            Context: {topic}
            
            Build your case with:
            - Core thesis and reasoning
            - Supporting evidence
            - Anticipated objections addressed
            """,
            agent=proponent,
            expected_output="Opening argument in favor of proposition"
        )
        
        rebuttal = Task(
            description=f"""Challenge the argument for: '{proposition}'
            
            Context: {topic}
            
            Counter with:
            - Logical flaws identified
            - Alternative interpretations
            - Counter-evidence
            - Stronger alternative position
            """,
            agent=opponent,
            expected_output="Rebuttal challenging the proposition",
            context=[opening_argument]
        )
        
        defense = Task(
            description=f"""Defend your position on: '{proposition}'
            
            Context: {topic}
            
            Address the rebuttal:
            - Clarify misunderstandings
            - Strengthen weak points
            - Provide additional evidence
            - Acknowledge valid criticisms
            """,
            agent=proponent,
            expected_output="Defense responding to rebuttal",
            context=[opening_argument, rebuttal]
        )
        
        synthesis = Task(
            description=f"""Synthesize the debate on: '{proposition}'
            
            Context: {topic}
            
            Provide:
            - Summary of key arguments from both sides
            - Valid points from each perspective
            - Areas of agreement and disagreement
            - Nuanced conclusion that acknowledges complexity
            - Conditions under which proposition holds/fails
            """,
            agent=moderator,
            expected_output="Balanced synthesis of debate",
            context=[opening_argument, rebuttal, defense]
        )
        
        crew = Crew(
            agents=[proponent, opponent, moderator],
            tasks=[opening_argument, rebuttal, defense, synthesis],
            process=Process.sequential,
            verbose=True
        )
        
        print(f"\n{'='*80}")
        print(f"Debate Simulation")
        print(f"Topic: {topic}")
        print(f"Proposition: {proposition}")
        print(f"{'='*80}\n")
        
        result = crew.kickoff()
        
        return {
            "topic": topic,
            "proposition": proposition,
            "result": result,
            "collaboration_type": "adversarial"
        }


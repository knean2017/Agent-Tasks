from crewai import Agent, Task, Crew, Process
from src.llm_config import OpenRouterLLM
from typing import Dict, Any, List


class IterativeRefinementCrew:
    """Demonstrates iterative collaboration where agents refine work through multiple cycles"""
    
    def __init__(self):
        self.llm_config = OpenRouterLLM.create(temperature=0.7)
    
    def iterative_document_creation(self, subject: str, doc_type: str = "technical specification") -> Dict[str, Any]:
        drafter = Agent(
            role="Document Drafter",
            goal=f"Create initial draft of {doc_type}",
            backstory=f"""You write clear first drafts of {doc_type}s. You focus on getting 
            ideas down and establishing structure, knowing refinement comes later.""",
            verbose=True,
            allow_delegation=False,
            llm=f"openrouter/{self.llm_config['model']}"
        )
        
        technical_reviewer = Agent(
            role="Technical Reviewer",
            goal="Ensure technical accuracy, completeness, and clarity",
            backstory="""You review documents for technical correctness, identify missing details, 
            and suggest improvements to technical explanations.""",
            verbose=True,
            allow_delegation=False,
            llm=f"openrouter/{self.llm_config['model']}"
        )
        
        editor = Agent(
            role="Senior Editor",
            goal="Refine language, structure, and overall quality",
            backstory="""You are a meticulous editor who improves clarity, consistency, and 
            readability. You reorganize content and polish language while preserving meaning.""",
            verbose=True,
            allow_delegation=False,
            llm=f"openrouter/{self.llm_config['model']}"
        )
        
        final_approver = Agent(
            role="Quality Approver",
            goal="Ensure document meets all quality standards and is ready for use",
            backstory="""You do final quality checks, ensure completeness, and verify the 
            document achieves its intended purpose.""",
            verbose=True,
            allow_delegation=False,
            llm=f"openrouter/{self.llm_config['model']}"
        )
        
        draft_task = Task(
            description=f"""Create initial draft of {doc_type} for: {subject}
            
            Include:
            - Clear objective/purpose
            - Main sections with key content
            - Technical details as appropriate
            - Examples where helpful
            
            Don't worry about perfection - focus on completeness.""",
            agent=drafter,
            expected_output=f"Complete first draft of {doc_type}"
        )
        
        technical_review_task = Task(
            description=f"""Review the draft {doc_type} for: {subject}
            
            Evaluate:
            - Technical accuracy
            - Missing technical details
            - Clarity of technical explanations
            - Logical flow
            
            Provide specific feedback and suggest improvements.""",
            agent=technical_reviewer,
            expected_output="Technical review with specific improvement recommendations",
            context=[draft_task]
        )
        
        editing_task = Task(
            description=f"""Revise the {doc_type} for: {subject}
            
            Apply technical review feedback and:
            - Improve clarity and readability
            - Strengthen structure
            - Enhance consistency
            - Polish language
            - Ensure proper formatting
            
            Produce a refined version.""",
            agent=editor,
            expected_output=f"Polished revised {doc_type}",
            context=[draft_task, technical_review_task]
        )
        
        approval_task = Task(
            description=f"""Final quality check of {doc_type} for: {subject}
            
            Verify:
            - All requirements met
            - Quality standards achieved
            - No remaining issues
            - Ready for intended use
            
            Provide final approval or note any remaining concerns.""",
            agent=final_approver,
            expected_output="Final approval and quality assessment",
            context=[draft_task, technical_review_task, editing_task]
        )
        
        crew = Crew(
            agents=[drafter, technical_reviewer, editor, final_approver],
            tasks=[draft_task, technical_review_task, editing_task, approval_task],
            process=Process.sequential,
            verbose=True
        )
        
        print(f"\n{'='*80}")
        print(f"Iterative Document Creation")
        print(f"Type: {doc_type}")
        print(f"Subject: {subject}")
        print(f"{'='*80}\n")
        
        result = crew.kickoff()
        
        return {
            "subject": subject,
            "document_type": doc_type,
            "result": result,
            "iterations": 4,
            "collaboration_type": "iterative_refinement"
        }


"""
Core multi-agent system components.

This package contains the foundational building blocks for the multi-agent system.
"""

from src.llm_config import OpenRouterLLM
from src.agents import ResearchAgents
from src.tasks import ResearchTasks
from src.crew import ResearchCrew
from src.tools import SearchTool, AnalysisTool, ValidationTool, SynthesisTool

__all__ = [
    'OpenRouterLLM',
    'ResearchAgents',
    'ResearchTasks',
    'ResearchCrew',
    'SearchTool',
    'AnalysisTool',
    'ValidationTool',
    'SynthesisTool',
]


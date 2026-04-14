"""
Collaboration pattern implementations.

This package contains different agent collaboration patterns for various use cases.
"""

from patterns.advanced_crews import ParallelResearchCrew
from patterns.debate_crew import DebateSimulationCrew
from patterns.iterative_crew import IterativeRefinementCrew

__all__ = [
    'ParallelResearchCrew',
    'DebateSimulationCrew',
    'IterativeRefinementCrew',
]


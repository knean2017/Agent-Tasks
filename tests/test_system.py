import unittest
from unittest.mock import Mock, patch, MagicMock
from src.agents import ResearchAgents
from src.tasks import ResearchTasks
from src.crew import ResearchCrew


class TestAgentCreation(unittest.TestCase):
    
    def setUp(self):
        self.mock_llm = Mock()
        self.agents = ResearchAgents(self.mock_llm)
    
    def test_coordinator_has_delegation(self):
        coordinator = self.agents.create_research_coordinator()
        self.assertTrue(coordinator.allow_delegation)
    
    def test_specialists_no_delegation(self):
        researcher = self.agents.create_data_researcher()
        analyst = self.agents.create_domain_analyst()
        validator = self.agents.create_quality_validator()
        writer = self.agents.create_synthesis_writer()
        
        self.assertFalse(researcher.allow_delegation)
        self.assertFalse(analyst.allow_delegation)
        self.assertFalse(validator.allow_delegation)
        self.assertFalse(writer.allow_delegation)
    
    def test_all_agents_have_roles(self):
        agents = self.agents.get_all_agents()
        for agent in agents:
            self.assertIsNotNone(agent.role)
            self.assertTrue(len(agent.role) > 0)
    
    def test_all_agents_have_goals(self):
        agents = self.agents.get_all_agents()
        for agent in agents:
            self.assertIsNotNone(agent.goal)
            self.assertTrue(len(agent.goal) > 0)
    
    def test_all_agents_have_backstories(self):
        agents = self.agents.get_all_agents()
        for agent in agents:
            self.assertIsNotNone(agent.backstory)
            self.assertTrue(len(agent.backstory) > 50)
    
    def test_correct_number_of_agents(self):
        agents = self.agents.get_all_agents()
        self.assertEqual(len(agents), 5)


class TestTaskCreation(unittest.TestCase):
    
    def setUp(self):
        self.mock_llm = Mock()
        self.agents = ResearchAgents(self.mock_llm)
        self.tasks = ResearchTasks(self.agents)
        self.topic = "Test Topic"
    
    def test_planning_task_has_no_context(self):
        task = self.tasks.create_planning_task(self.topic)
        self.assertIsNone(task.context)
    
    def test_data_task_has_no_context(self):
        task = self.tasks.create_data_gathering_task(self.topic)
        self.assertIsNone(task.context)
    
    def test_analysis_task_has_context(self):
        task = self.tasks.create_analysis_task(self.topic)
        self.assertIsNotNone(task.context)
        self.assertEqual(len(task.context), 1)
    
    def test_validation_task_has_multiple_contexts(self):
        task = self.tasks.create_validation_task(self.topic)
        self.assertIsNotNone(task.context)
        self.assertEqual(len(task.context), 2)
    
    def test_synthesis_task_has_all_contexts(self):
        task = self.tasks.create_synthesis_task(self.topic)
        self.assertIsNotNone(task.context)
        self.assertEqual(len(task.context), 3)
    
    def test_all_tasks_have_descriptions(self):
        tasks = self.tasks.get_all_tasks(self.topic)
        for task in tasks:
            self.assertIsNotNone(task.description)
            self.assertIn(self.topic, task.description)
    
    def test_all_tasks_have_expected_output(self):
        tasks = self.tasks.get_all_tasks(self.topic)
        for task in tasks:
            self.assertIsNotNone(task.expected_output)
            self.assertTrue(len(task.expected_output) > 0)
    
    def test_correct_number_of_tasks(self):
        tasks = self.tasks.get_all_tasks(self.topic)
        self.assertEqual(len(tasks), 5)


class TestCrewConfiguration(unittest.TestCase):
    
    @patch('crew.OpenRouterLLM.create')
    def test_crew_initialization(self, mock_llm_create):
        mock_llm_create.return_value = Mock()
        crew = ResearchCrew(temperature=0.7, verbose=True)
        
        self.assertIsNotNone(crew.llm)
        self.assertIsNotNone(crew.agents)
        self.assertTrue(crew.verbose)
    
    @patch('crew.OpenRouterLLM.create')
    def test_empty_topic_raises_error(self, mock_llm_create):
        mock_llm_create.return_value = Mock()
        crew = ResearchCrew()
        
        with self.assertRaises(ValueError):
            crew.research("")
    
    @patch('crew.OpenRouterLLM.create')
    def test_none_topic_raises_error(self, mock_llm_create):
        mock_llm_create.return_value = Mock()
        crew = ResearchCrew()
        
        with self.assertRaises(ValueError):
            crew.research(None)
    
    @patch('crew.OpenRouterLLM.create')
    def test_whitespace_topic_raises_error(self, mock_llm_create):
        mock_llm_create.return_value = Mock()
        crew = ResearchCrew()
        
        with self.assertRaises(ValueError):
            crew.research("   ")


class TestToolFunctionality(unittest.TestCase):
    
    def test_search_tool_returns_results(self):
        from src.tools import SearchTool
        tool = SearchTool()
        result = tool.search("test query")
        
        self.assertIsNotNone(result)
        self.assertIn("test query", result)
    
    def test_analysis_tool_sentiment(self):
        from src.tools import AnalysisTool
        tool = AnalysisTool()
        result = tool.analyze_sentiment("This is a test text")
        
        self.assertIn("length", result)
        self.assertIn("complexity", result)
    
    def test_validation_tool_verify(self):
        from src.tools import ValidationTool
        tool = ValidationTool()
        claims = ["claim1", "claim2"]
        result = tool.verify_claims(claims)
        
        self.assertEqual(len(result), 2)
        self.assertIn("claim1", result)
    
    def test_synthesis_tool_merge(self):
        from src.tools import SynthesisTool
        tool = SynthesisTool()
        sources = [{"id": 1}, {"id": 2}]
        result = tool.merge_insights(sources)
        
        self.assertEqual(result["total_sources"], 2)
        self.assertTrue(result["synthesis_complete"])


class TestInformationFlow(unittest.TestCase):
    
    def setUp(self):
        self.mock_llm = Mock()
        self.agents = ResearchAgents(self.mock_llm)
        self.tasks = ResearchTasks(self.agents)
    
    def test_sequential_dependency_chain(self):
        data_task = self.tasks.create_data_gathering_task("test")
        analysis_task = self.tasks.create_analysis_task("test")
        validation_task = self.tasks.create_validation_task("test")
        synthesis_task = self.tasks.create_synthesis_task("test")
        
        self.assertIn(data_task, analysis_task.context)
        self.assertIn(data_task, validation_task.context)
        self.assertIn(analysis_task, validation_task.context)
        self.assertIn(data_task, synthesis_task.context)
        self.assertIn(analysis_task, synthesis_task.context)
        self.assertIn(validation_task, synthesis_task.context)
    
    def test_task_agents_are_different(self):
        tasks = self.tasks.get_all_tasks("test")
        agents = [task.agent for task in tasks]
        unique_agents = set(agent.role for agent in agents)
        
        self.assertEqual(len(unique_agents), 5)


if __name__ == '__main__':
    unittest.main()


import os
import sys
import warnings

os.environ["LITELLM_LOG"] = "ERROR"
os.environ["LITELLM_DROP_PARAMS"] = "True"

import logging
logging.basicConfig(level=logging.WARNING)
for logger_name in ['litellm', 'LiteLLM', 'httpx', 'openai']:
    logging.getLogger(logger_name).setLevel(logging.ERROR)
    logging.getLogger(logger_name).propagate = False

warnings.filterwarnings("ignore")

from dotenv import load_dotenv
import litellm

load_dotenv()

litellm.suppress_debug_info = True
litellm.drop_params = True
try:
    litellm.set_verbose = False
except:
    pass


class OpenRouterLLM:
    """
    Factory for CrewAI-compatible LLM configuration.
    
    CrewAI 1.9+ uses environment variables for custom LLM providers.
    This sets up OpenRouter configuration that CrewAI will use automatically.
    """
    
    @staticmethod
    def create(temperature: float = 0.7, model: str = None):
        """
        Configure environment for OpenRouter with CrewAI.
        Returns the model string that CrewAI expects.
        """
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            raise ValueError(
                "OPENROUTER_API_KEY not found in environment variables. "
                "Please create a .env file with your OpenRouter API key."
            )
        
        model_name = model or os.getenv("MODEL_NAME", "openai/gpt-3.5-turbo")
        base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
        
        os.environ["OPENAI_API_KEY"] = api_key
        os.environ["OPENAI_API_BASE"] = base_url
        
        return {
            "model": model_name,
            "temperature": temperature,
            "api_key": api_key,
            "base_url": base_url
        }



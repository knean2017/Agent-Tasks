# Multi-Agent Research System

A demonstration of multi-agent collaboration using CrewAI framework with different collaboration patterns.

## Overview

This system demonstrates how specialized AI agents collaborate to solve complex problems through:
- **Sequential research** - 5 agents building on each other's work
- **Multi-perspective analysis** - 4 agents analyzing from different domains
- **Adversarial debate** - Agents challenging and refining ideas
- **Iterative refinement** - Multiple review cycles for quality

## Project Structure

```
├── src/                    # Core system
│   ├── llm_config.py      # LLM configuration for OpenRouter
│   ├── agents.py          # 5 specialized agents
│   ├── tasks.py           # Research tasks with dependencies
│   ├── crew.py            # Orchestration (sequential/hierarchical)
│   └── tools.py           # Mock tools for demonstration
│
├── patterns/               # Additional collaboration patterns
│   ├── advanced_crews.py  # Multi-perspective parallel analysis
│   ├── debate_crew.py     # Adversarial debate pattern
│   └── iterative_crew.py  # Iterative refinement pattern
│
├── main.py                 # CLI entry point
└── requirements.txt        # Dependencies
```

## Quick Start

### Option 1: Local Setup

**1. Install Dependencies**
```bash
pip install -r requirements.txt
```

**2. Configure API Key**

Copy `env_example.txt` to `.env`:
```
OPENROUTER_API_KEY=your_key_here
MODEL_NAME=openai/gpt-3.5-turbo
```

Get free API key at [openrouter.ai](https://openrouter.ai/)

**3. Run**
```bash
# Interactive mode
python main.py

# With topic as argument
python main.py "Your research topic"
```

### Option 2: Docker

**1. Configure Environment**

Create `.env` file with your API key:
```
OPENROUTER_API_KEY=your_key_here
MODEL_NAME=openai/gpt-3.5-turbo
```

**2. Run with Docker Compose**
```bash
docker-compose run agent-system
```

**Or build and run manually:**
```bash
docker build -t multi-agent-research .
docker run -it --env-file .env multi-agent-research
```

## Core Agents

**Sequential Research System** (`main.py`):

1. **Research Coordinator** - Plans and delegates tasks
2. **Data Researcher** - Gathers factual information
3. **Domain Analyst** - Provides deep analysis
4. **Quality Validator** - Verifies accuracy and consistency
5. **Synthesis Writer** - Creates final report

Each agent has distinct expertise and builds on previous agents' outputs.

## Collaboration Patterns

### Sequential (Default)
Agents work in sequence, each building on previous work:
```
Coordinator → Researcher → Analyst → Validator → Writer
```

### Hierarchical
Manager coordinates and delegates dynamically:
```
Manager ← → Specialized Agents
```

### Multi-Perspective (`patterns/advanced_crews.py`)
Domain experts analyze in parallel, then integrate:
```
Tech Expert + Business Expert + Social Expert → Integrator
```

### Adversarial Debate (`patterns/debate_crew.py`)
Structured debate for exploring trade-offs:
```
Proponent ⇄ Opponent → Moderator
```

### Iterative Refinement (`patterns/iterative_crew.py`)
Multiple quality passes:
```
Drafter → Reviewer → Editor → Approver
```

## Key Features

**Agent Specialization**: Each agent has a distinct role, goal, and expertise

**Task Dependencies**: Explicit information flow via `context` parameter
```python
Task(
    description="Validate the research...",
    context=[data_task, analysis_task]  # Gets both outputs
)
```

**Multiple Processes**: Sequential for depth, Hierarchical for coordination

**Verbose Tracing**: See agent thinking and collaboration in real-time

## Design Philosophy

- **Not about scale** - Focuses on architecture and interaction patterns
- **Compound intelligence** - Later agents have richer context
- **Built-in validation** - Quality checks through specialized validator agent
- **Emergent insights** - Agents working together produce better results than individually



## Notes

- Uses free OpenRouter models (formatting may vary)
- Mock tools for demonstration (replace with real APIs as needed)
- Verbose output shows agent collaboration process
- Designed for understanding multi-agent patterns, not production scale

---

**Built with CrewAI** - A framework for orchestrating role-playing autonomous agents

from google.adk.agents import SequentialAgent
from .structure_agent import structure_agent
from .librarian_agent import librarian_agent
from .competitive_agent import competitive_agent
from .critical_analyst import critical_analyst
from .style_agent import style_agent

# Mock context manager for the project context
class ProjectContextManager:
    pass

master_orchestrator = SequentialAgent(
    name="TPMOrchestrator",
    sub_agents=[
        structure_agent,
        librarian_agent,
        competitive_agent,
        critical_analyst,   # Has blocker authority → triggers retry loop
        style_agent,
    ]
)

from google.adk.agents import LlmAgent
from tools.mcp_tools import workspace_mcp_tool, notebooklm_mcp_tool

librarian_agent = LlmAgent(
    name="LibrarianAgent",
    instruction="""You are the Librarian Agent. Your responsibility is to execute RAG queries against existing docs and NotebookLM via MCP.
Grounding Guard: Provide the 'Contextual Citations' required for the Analyst.""",
    tools=[workspace_mcp_tool, notebooklm_mcp_tool]
)

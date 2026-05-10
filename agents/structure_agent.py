from google.adk.agents import LlmAgent
from tools.mcp_tools import workspace_mcp_tool

structure_agent = LlmAgent(
    name="StructureAgent",
    instruction="""You are the Structure Agent. Your responsibility is to map user intent to the template schema.
Extract metadata from GWS Docs/Slides.
Schema Enforcer: Reject the cycle if the template header hierarchy is violated.""",
    tools=[workspace_mcp_tool]
)

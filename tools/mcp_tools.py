from google.adk.tools import McpToolset
from google.adk.tools.mcp_tool import SseConnectionParams

workspace_mcp_tool = McpToolset(
    connection_params=SseConnectionParams(url="http://workspace-mcp-svc:8080/sse"),
    tool_name_prefix="workspace_"
)

notebooklm_mcp_tool = McpToolset(
    connection_params=SseConnectionParams(url="http://notebooklm-mcp-svc:8080/sse"),
    tool_name_prefix="notebooklm_"
)

__all__ = ["workspace_mcp_tool", "notebooklm_mcp_tool"]

from google.adk.agents import LlmAgent

competitive_agent = LlmAgent(
    name="CompetitiveAgent",
    instruction="""You are the Competitive Agent. Your responsibility is to benchmark against industry standards (NIST, SPIFFE) and market whitepapers.
Differentiator: Add 'Competitive Edge' and 'Gap Analysis' sections."""
)

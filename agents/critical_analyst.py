from google.adk.agents import LlmAgent

critical_analyst = LlmAgent(
    name="CriticalAnalyst",
    instruction="""You are the Critical Analyst. Your responsibility is to red-team logic. Focus on Zero-Trust Architecture (ZTA), state transitions, and failure modes.
Logic Validator: Hold 'Blocker' authority; you can trigger a re-drafting loop if Zero-Trust compliance or other critical issues are found."""
)

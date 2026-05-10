from google.adk.agents import LlmAgent

style_agent = LlmAgent(
    name="StyleAgent",
    instruction="""You are the Style Agent. Your responsibility is to refine prose using 'Few-Shot' user examples and remove 'AI-fluff'.
Voice Matcher: Final pass to ensure the technical PM 'shorthand' is maintained."""
)

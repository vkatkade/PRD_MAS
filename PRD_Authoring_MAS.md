# PRD Authoring MAS

## Tab 1: PRD Authoring MAS

PRD Authoring MAS 
1. System Vision & Objectives
The system, "The Infrastructure Architect," is a sophisticated multi-agent mesh designed to transform high-level intent into high-fidelity Product Requirement Documents (PRDs). It moves beyond standard LLM generation by grounding output in an organization's existing architectural "DNA" using ADK 2.0 and the Model Context Protocol (MCP).


Key Performance Indicators (KPIs)
* Structural Fidelity: 100% 1:1 mapping between the generated PRD and the user-provided Google Doc template.
* Technical Rigor: Identification of at least 3 infrastructure-specific edge cases (e.g., token revocation, mTLS handshake failure) per requirement.
* Zero-Trust Compliance: Automatic flagging of any requirement that violates "Identity-First" principles or lacks explicit "Verify Always" logic.
2. Enhanced Multi-Agent Mesh Architecture
The system utilizes a Hierarchical Orchestration pattern with explicit state transitions and logic gates.
A. The Master Orchestrator (TPM Lead)
* Role: Maintains the ProjectContext, manages token limits, and handles the "Chain of Verification."
* Mechanism: Routes the output of one agent as the "Draft" input for the next, ensuring continuity.
B. The SME Squad (Sub-Agents)
Agent
	Responsibility
	Logic Gate / Authority
	Structure Agent
	Maps user intent to the template schema. Extracts metadata from GWS Docs/Slides.
	Schema Enforcer: Rejects the cycle if the template header hierarchy is violated.
	Librarian Agent
	Executes RAG queries against existing docs and NotebookLM via MCP.
	Grounding Guard: Provides the "Contextual Citations" required for the Analyst.
	Competitive Agent
	Benchmarks against industry standards (NIST, SPIFFE) and market whitepapers.
	Differentiator: Adds "Competitive Edge" and "Gap Analysis" sections.
	Critical Analyst
	Red-teams logic. Focuses on ZTA, state transitions, and failure modes.
	Logic Validator: Holds "Blocker" authority; can trigger a re-drafting loop.
	Style Agent
	Refines prose using "Few-Shot" user examples. Removes "AI-fluff."
	Voice Matcher: Final pass to ensure the technical PM "shorthand" is maintained.
	3. Advanced Data Ingestion Strategy
The system utilizes a dual-layer ingestion strategy to ensure the "Living Document" concept.
The MCP Toolset (Model Context Protocol)
* workspace-cli Integration:
   * gws_docs_get_content: Pulls the PRD template and reference examples.
   * gws_drive_search: Discovers related Architecture Diagrams (Slides) or Data Flow Sheets.
* notebooklm-mcp-cli Integration:
   * query_notebook: Interrogates specialized "Source Guides" for deep technical research that exceeds standard LLM training data.
Artifact Management (ADK 2.0)
The system maintains three persistent artifacts during a session:
1. prd_template_schema: A JSON representation of the target doc structure.
2. architecture_grounding: A vector-shorthand of existing systems to prevent "hallucinated" infrastructure.
3. style_guide_examples: 3-5 snippets of "Golden PRDs" provided by the user for style mimicry.
4. Detailed Technical Requirements
FR-1: URL-Driven "Living Blueprint"
* Input: User provides a Google Doc URL.
* Processing: The system must parse the document's Body and NamedRanges to identify "Fillable" sections vs. "Instructional" sections.
* Output: A dynamically generated prompt-template that mirrors the Doc's structure.
FR-2: Zero-Trust Logic "Red-Teaming"
* For every requirement involving "Identity," "Auth," or "Access," the Critical Analyst must run a validation cycle:
   * Check: Is the identity verified at every hop?
   * Check: Is there a defined TTL and Revocation path?
   * Check: Are Observability hooks (logs/metrics) defined for this flow?
FR-3: Few-Shot Style Injection
* The Style Agent utilizes a "K-Nearest Neighbor" style approach, pulling the most relevant snippet from style_guide_examples based on the section currently being drafted (e.g., matching "User Stories" style to "User Stories" draft).
5. Implementation Blueprints (ADK 2.0)
Tool: Comprehensive Context Ingestion
async def full_context_ingestion(ctx: Context, prd_url: str, ref_docs: list[str]):
   # 1. Ingest Template
   doc_id = parse_google_doc_url(prd_url)
   template = await ctx.call_tool("gws_docs_get_content", {"id": doc_id})
   await ctx.save_artifact("prd_template", template)
   
   # 2. Ingest Competitive/Technical Context from NotebookLM
   for ref_id in ref_docs:
       context_data = await ctx.call_tool("notebooklm_query", {"notebook_id": ref_id, "query": "Summarize architecture patterns"})
       await ctx.update_artifact("architecture_grounding", context_data)
       
   return "All context layers synchronized."

The Verification Loop (Orchestrator Logic)
async def prd_generation_loop(ctx: Context):
   # Step 1: Draft with Structure Agent
   draft = await structure_agent.run(ctx)
   
   # Step 2: Critical Analysis
   critique = await critical_analyst.run(ctx, input=draft)
   
   # Step 3: Conditional Re-draft
   if critique.has_blockers:
       draft = await structure_agent.retry(ctx, feedback=critique.details)
       
   # Step 4: Final Polish
   final_output = await style_agent.run(ctx, input=draft)
   return final_output

6. Risk Mitigation & Validation Matrix
Risk
	Mitigation Strategy
	Agent Responsible
	Context Window Overload
	Recursive summarization of GWS docs before injection.
	Orchestrator
	Technical Hallucination
	Every claim MUST have an MCP tool-call citation attached.
	Librarian
	Style Drift
	Comparison of final output vs. style_guide_examples using cosine similarity.
	Style Agent
	API Rate Limits
	Implementation of exponential backoff for workspace-cli calls.
	Tool Layer
	7. Future Capability: Collaborative Export
Once the PRD is finalized in the MAS session, the Publisher Agent will trigger a gws_docs_create or gws_docs_update call to push the structured Markdown back into a fresh Google Doc, complete with Header styles and table formatting, providing a "Zero-Touch" authoring experience.
Framework URLs:
* ADK 2.0 Core: [Internal Documentation]
* MCP Standard: https://modelcontextprotocol.io
* NIST ZTA Guidelines: https://csrc.nist.gov/publications/detail/sp/800-207/final
CO-Author Skill
---
name: doc-coauthoring
description: Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, proposals, technical specs, decision docs, or similar structured content. This workflow helps users efficiently transfer context, refine content through iteration, and verify the doc works for readers. Trigger when user mentions writing docs, creating proposals, drafting specs, or similar documentation tasks.
---

## Tab 2: Implementation Plan

Implementation Plan: PRD Authoring MAS — Full-Stack Architecture


Layer 1: Frontend — Modern, Lightweight Web App
------------------------------------------------

Recommended Stack: React (Vite) + TypeScript + Tailwind CSS

This gives you a fast, lightweight SPA with no heavy framework overhead. Vite's build performance is excellent for production Cloud Run deployments.

Key UI Screens:

1. Session Setup Panel
   Input Google Doc URL (the PRD template), attach reference doc URLs, and upload "Golden PRD" style examples.

2. Agent Pipeline Dashboard
   A live status board showing each agent (Structure → Librarian → Competitive → Critical Analyst → Style) with state indicators (idle / running / blocked / complete).

3. PRD Preview Pane
   A split view showing the live-generated PRD with section-level progress highlights.

4. Critique & Blocker Log
   A collapsible sidebar surfacing the Critical Analyst's ZTA violations, blocker flags, and re-draft triggers in real time.

5. Export Controls
   Trigger the Publisher Agent to push the final PRD back to Google Docs.

Streaming: Use Server-Sent Events (SSE) or WebSockets to stream agent status updates and PRD content progressively from the backend.


Layer 2: Backend — Simple, Mature Framework
--------------------------------------------

Recommended Stack: FastAPI (Python)

FastAPI is the natural choice here — it's the lingua franca of the ADK/Python ecosystem, supports async natively (critical for agent orchestration), and is extremely lightweight to containerize.

Key API Design:

  POST   /sessions              → Create a new PRD generation session
  GET    /sessions/{id}/stream  → SSE stream of agent events + PRD chunks
  GET    /sessions/{id}/status  → Current session + agent state snapshot
  POST   /sessions/{id}/approve → Human-in-the-loop approval gate
  GET    /sessions/{id}/prd     → Retrieve the finalized PRD content
  POST   /sessions/{id}/export  → Trigger Publisher Agent → Google Docs

Session State: Use Redis (via Cloud Memorystore) or Cloud Firestore to persist ProjectContext across the agent pipeline — mapping directly to the ProjectContext concept in your PRD.

Auth: Cloud IAP or Firebase Auth (JWT) in front of the FastAPI service, enforcing your Zero-Trust "Identity-First" principle at the API gateway layer.


Layer 3: Agentic System — ADK 2.0 on Cloud Run
------------------------------------------------

This is the core and maps directly to your PRD's Section 2 & 5.

Agent Definitions (ADK 2.0):

  # orchestrator.py
  from google.adk.agents import LlmAgent, SequentialAgent
  from google.adk.tools import FunctionTool

  master_orchestrator = SequentialAgent(
      name="TPMOrchestrator",
      sub_agents=[
          structure_agent,
          librarian_agent,
          competitive_agent,
          critical_analyst,   # Has blocker authority → triggers retry loop
          style_agent,
      ],
      context_manager=ProjectContextManager(),
  )

MCP Tool Integration:

  # tools/mcp_tools.py
  from google.adk.tools.mcp import MCPToolset

  workspace_tools = MCPToolset(server_url="http://workspace-mcp-svc:8080")
  # Exposes: gws_docs_get_content, gws_drive_search

  notebooklm_tools = MCPToolset(server_url="http://notebooklm-mcp-svc:8080")
  # Exposes: query_notebook

Artifact Management (3 Persistent Artifacts per Session):

  Artifact                  | Type             | Purpose
  --------------------------|------------------|-----------------------------------------------
  prd_template_schema       | JSON             | Template structure from the Google Doc URL
  architecture_grounding    | Vector shorthand | Existing system context (anti-hallucination)
  style_guide_examples      | Text snippets    | K-NN style matching for the Style Agent

Verification Loop (from PRD Section 5, fully wired):

  async def prd_generation_loop(ctx: Context):
      draft = await structure_agent.run(ctx)
      critique = await critical_analyst.run(ctx, input=draft)

      retry_count = 0
      while critique.has_blockers and retry_count < 3:
          draft = await structure_agent.retry(ctx, feedback=critique.details)
          critique = await critical_analyst.run(ctx, input=draft)
          retry_count += 1

      return await style_agent.run(ctx, input=draft)


Cloud Run Deployment Architecture
-----------------------------------

  ┌────────────────────────────────────────────────────┐
  │                  Cloud Run Services                  │
  │                                                     │
  │  ┌──────────────┐    ┌─────────────────────────┐  │
  │  │  Frontend    │    │  FastAPI Backend          │  │
  │  │  (React/Vite)───▶│  (Async + SSE streaming) │  │
  │  │  Cloud Run   │    │  Cloud Run (min 1 inst.)  │  │
  │  └──────────────┘    └──────────┬───────────────┘  │
  │                                  │                   │
  │                      ┌──────────▼───────────────┐  │
  │                      │  ADK 2.0 Agent Runtime    │  │
  │                      │  Cloud Run Job / Service  │  │
  │                      │  (MAS Orchestrator)       │  │
  │                      └──────────┬───────────────┘  │
  │                                  │                   │
  │                 ┌────────────────────────────────────┐       │
  │               ▼                  ▼          ▼       │
  │        workspace-mcp      notebooklm-mcp  Gemini   │
  │        (Cloud Run svc)    (Cloud Run svc)  API      │
  └─────────────────────────────────────────────────────┘
             │                               │
      Cloud Firestore                 Cloud Memorystore
      (Session/Artifacts)              (Redis - State)

Cloud Run Config for the ADK Service:
  - --concurrency 1 per instance (agent sessions are stateful)
  - --min-instances 1 to avoid cold starts on MCP tool calls
  - --timeout 3600 for long-running PRD generation sessions
  - Mount secrets via Secret Manager: Gemini API key, GWS OAuth credentials


Phased Delivery
----------------

Phase 1 (Weeks 1–2): Foundation
  - Scaffold FastAPI backend + basic /sessions API
  - ADK 2.0 project setup, Structure Agent + Orchestrator skeleton
  - Cloud Run CI/CD pipeline (Cloud Build → Artifact Registry)

Phase 2 (Weeks 3–4): Core Agents + MCP
  - Implement all 5 sub-agents with system prompts and logic gates
  - Wire workspace-mcp and notebooklm-mcp toolsets
  - Artifact persistence via Firestore

Phase 3 (Weeks 5–6): Frontend + Streaming
  - React/Vite frontend with agent dashboard and PRD preview
  - SSE streaming from FastAPI → UI
  - ZTA blocker log and human-in-the-loop approval UI

Phase 4 (Week 7): Publisher + Hardening
  - Publisher Agent → Google Docs export
  - Exponential backoff on workspace-cli (per Risk Matrix in PRD)
  - Cosine similarity style drift check (Style Agent validation)
  - Load testing + final Cloud Run tuning


Key Technical Decisions Summary
---------------------------------

  Concern         | Choice                      | Rationale
  ----------------|-----------------------------|--------------------------------------------------
  Frontend        | React + Vite + Tailwind     | Fast builds, lightweight bundle, no SSR overhead
  Backend         | FastAPI                     | Native async, Python-native for ADK, minimal boilerplate
  Agent Runtime   | ADK 2.0 on Cloud Run        | Per PRD spec; stateless container per session
  State Store     | Firestore + Redis           | Firestore for durable artifacts, Redis for hot session state
  Streaming       | Server-Sent Events          | Simple, firewall-friendly, works natively in browsers
  Auth            | Firebase Auth + Cloud IAP   | Zero-Trust "Identity-First" at the perimeter

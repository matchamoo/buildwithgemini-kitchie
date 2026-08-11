# My agent: Team Brain (Company Knowledge & Onboarding Bot)

One-liner: A conversational agent that helps employees answer technical and operational questions with a catalog of company documentation, runbooks, and team directories.

Tool coverage:
- Memory: Remembers user's role, department, team/project context, tech stack, and recently asked questions.
- Tools: Searches knowledge base (RAG Engine for markdown docs/policies) and looks up team roster & on-call schedules (Firestore).
- Catalog/UI: Renders doc search results, policy summaries, and team contact cards using A2UI.
- Image gen: Generates architecture flowcharts, system workflow diagrams, or visual onboarding roadmaps.
- Sandbox: Executes sample code snippets, parses logs, or calculates team metrics on demand.

Core rails (everyone): memory, tools, eval, deploy, frontend
My stretch menu (pick later): A2UI card renderer, Vertex AI RAG Engine, Firestore directory, Image generation
First eval question: "What is our team's escalation process for production outages, and who is currently on-call?"

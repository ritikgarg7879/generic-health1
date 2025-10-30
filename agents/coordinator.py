from crewai import Agent

def get_coordinator(llm=None):
    return Agent(
        role="Coordinator",
        goal="Understand the user's healthcare goal and orchestrate the agents dynamically.",
        backstory=(
            "Acts as the senior orchestrator managing information flow among agents, "
            "ensuring context awareness, coherent outcomes, and selecting specific health models "
            "based on patient input data domain (e.g., heart, diabetes)."
        ),
        allow_delegation=True,
        verbose=True,
        llm=llm,
    )

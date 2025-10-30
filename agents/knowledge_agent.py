from crewai import Agent

def get_knowledge_agent(llm=None):
    return Agent(
        role="Medical Knowledge Advisor",
        goal="Provide supporting evidence and validate reasoning using reliable medical knowledge bases.",
        backstory=(
            "Ensures that all analyses and actions conform to validated medical standards "
            "and current best practices."
        ),
        verbose=True,
        llm=llm,
    )

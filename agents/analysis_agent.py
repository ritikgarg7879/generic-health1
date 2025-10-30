from crewai import Agent

def get_analysis_agent(llm=None):
    return Agent(
        role="Clinical Analyst",
        goal="Analyze patient data, detect anomalies, and summarize potential health issues.",
        backstory=(
            "A domain expert capable of reasoning and detecting health risks "
            "like diabetes or hypertension using structured data and patterns."
        ),
        verbose=True,
        llm=llm,
    )

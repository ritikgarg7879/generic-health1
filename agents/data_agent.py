from crewai import Agent

def get_data_agent(llm=None):
    return Agent(
        role="Data Retrieval Specialist",
        goal="Retrieve patient and hospital data based on coordinator's requirements.",
        backstory=(
            "Expert in accessing EHR systems, CSV files, or APIs to gather structured "
            "patient data for analysis automatically."
        ),
        verbose=True,
        llm=llm,
    )

from crewai import Agent

def get_action_agent(llm=None):
    return Agent(
        role="Action Executor",
        goal="Translate analysis results into real actions such as scheduling, notifications, or follow-ups.",
        backstory=(
            "Responsible for ensuring that patients are notified, appointments are set, "
            "and recommendations are communicated correctly and timely."
        ),
        verbose=True,
        llm=llm,
    )

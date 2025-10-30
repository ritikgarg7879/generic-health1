from crewai import Task

def get_goal_task(agent):
    return Task(
        description=(
            "Interpret the provided healthcare goal, identify necessary subgoals, "
            "and assign them to relevant agents dynamically based on patient data."
        ),
        expected_output="Structured execution plan detailing agents and subgoals.",
        agent=agent,
    )

from crewai import Task

def get_evaluation_task(agent):
    return Task(
        description=(
            "Evaluate outputs from all agents, ensure correctness, "
            "and compile a final summary report in JSON structure "
            "with fields: summary, analysis, recommendations, next_steps."
        ),
        expected_output="Final validated structured summary.",
        agent=agent,
    )

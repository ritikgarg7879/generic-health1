import os
from textwrap import dedent
from typing import Dict, Any
from crewai import Agent, Task, Crew, Process

# Load API keys from environment variables or set here for testing
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "gsk_**************")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "sk-****************")

# Choose which model provider to use
MODEL_PROVIDER = os.getenv("MODEL_PROVIDER", "groq")  # or "openai"

from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI

if MODEL_PROVIDER.lower() == "openai":
    llm = ChatOpenAI(
        openai_api_key=OPENAI_API_KEY,
        model="gpt-4o-mini",
        temperature=0.7
    )
else:
    llm = ChatGroq(
        api_key=GROQ_API_KEY,
        model="mixtral-8x7b",
        temperature=0.7
    )

# Import agents and tasks from respective files
from action_agent import get_action_agent
from analysis_agent import get_analysis_agent
from coordinator import get_coordinator
from data_agent import get_data_agent
from knowledge_agent import get_knowledge_agent
from evaluate_task import get_evaluation_task
from goal_task import get_goal_task

class GenericHealthcareCrew:
    """
    CrewAI healthcare automation system for analyzing patients and
    automatically booking hospital appointments + giving recommendations.
    """

    def __init__(self):
        self.llm = llm
        self.llm_config = {"llm": self.llm}

        # Instantiate agents
        self.coordinator = get_coordinator(llm=self.llm)
        self.data_agent = get_data_agent(llm=self.llm)
        self.analysis_agent = get_analysis_agent(llm=self.llm)
        self.knowledge_agent = get_knowledge_agent(llm=self.llm)
        self.action_agent = get_action_agent(llm=self.llm)

        # Tasks handled primarily by coordinator
        self.goal_task = get_goal_task(agent=self.coordinator)
        self.evaluation_task = get_evaluation_task(agent=self.coordinator)

        # Setup crew with hierarchical process
        self.crew = Crew(
            agents=[
                self.coordinator,
                self.data_agent,
                self.analysis_agent,
                self.knowledge_agent,
                self.action_agent,
            ],
            tasks=[self.goal_task, self.evaluation_task],
            process=Process.hierarchical,
            manager_agent=None,
            verbose=True,
        )

    def run(self, goal: str, context: Dict[str, Any]):
        """Run the hierarchical crew workflow."""
        inputs = {"goal": goal, "context": context}
        result = self.crew.kickoff(inputs=inputs)
        return result

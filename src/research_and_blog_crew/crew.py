from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from dotenv import load_dotenv
import os
from crewai import LLM
from pydantic import BaseModel , Field
load_dotenv()
llm = LLM(
    model="openrouter/qwen/qwen3-coder:free",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENAI_API_KEY")
)

class StructuredOutput(BaseModel):
    output : str = Field(default="")

#defining the class for crew
#Using CrewBase decorator to add extra functionalities in my class
@CrewBase
class ResearchAndBlogCrew(): #same name as crewai project

    agents : list[BaseAgent]
    tasks : list[Task]

    #define paths of config files
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    #------Agents-------
    #order of agents doesn't matter
    #agent decorator
    @agent
    def report_generator(self) -> Agent:
        return Agent(
            config = self.agents_config["report_generator"],
            llm=llm
        )
    
    @agent
    def blog_writer(self) -> Agent:
        return Agent(
            config = self.agents_config["blog_writer"],
            llm=llm
        )
    
    #-------Tasks------
    #Tasks need to be in order of execution
    #task decorator
    @task
    def report_task(self) -> Task:
        return Task(
            config = self.tasks_config["report_task"]
        )
    
    @task
    def blog_task(self) -> Task:
        return Task(
            config = self.tasks_config["blog_task"],
            output_file = "blogs/blog.md"
        )
    
    #-----------Crew-----------
    #Using crew decorator to define crew
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose = True,
            llm=llm
        )
from crewai import Agent, Crew, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerpApiGoogleSearchTool

@CrewBase
class BlogGeneratorCrew():
    agents_config  = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"
    
    @agent
    def research_agent(self):
        return Agent(
            config=self.agents_config["research_agent"], # type: ignore[index]
            tools=[SerpApiGoogleSearchTool()],
            verbose=True,
        )
    @agent
    def writer_agent(self):
        return Agent(
            config=self.agents_config["writer_agent"],# type: ignore[index]
            verbose=True,
        )
    @task
    def research_task(self):
        return Task(
            config=self.tasks_config["research_task"],# type: ignore[index]
            agent=self.research_agent(),
        )
    @task
    def writer_task(self):
        return Task(
            config=self.tasks_config["writer_task"],# type: ignore[index]
            agent=self.writer_agent(),
        )
    @crew
    def crew(self):
        return Crew(
            agents=[self.research_agent(), self.writer_agent()],
            tasks=[self.research_task(), self.writer_task()],
        )
if __name__ == "__main__":
    blog_generator_crew = BlogGeneratorCrew()
    result = blog_generator_crew.crew().kickoff(inputs={
        'topic': 'Are we in an AI bubble?'
    })

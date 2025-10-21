from crewai import Agent, Task, Crew, LLM
from crewai_tools import SerpApiGoogleSearchTool


from dotenv import load_dotenv
load_dotenv()

llm = LLM(
    model="gpt-4o-mini",
)

research_agent = Agent(
    role="Research Agent",
    goal="Research the topic and provide a complete information on the {topic}",
    backstory="You are a research agent with a passion for researching topics",
    tools=[SerpApiGoogleSearchTool()],
    llm=llm,
    verbose=True
)


writer_agent = Agent(
    role="Write Agent",
    goal="Write the article based on the research",
    backstory="You are a write agent with a passion for writing articles",
    llm=llm,
    verbose=True
)

research_task = Task(
    description="Research the topic and provide a complete information on the {topic}",
    agent=research_agent,
    expected_output="A complete information on the {topic}",
    verbose=True
)

writer_task = Task(
    description="Write the article based on the research",
    agent=writer_agent,
    expected_output="A written article",
    verbose=True
)


crew = Crew(
    agents=[research_agent,writer_agent],
    tasks=[research_task,writer_task]
)

crew.kickoff(inputs={
    'topic': 'How AI influencing chidren?'
})
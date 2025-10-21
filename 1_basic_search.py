from crewai import Agent, Task, Crew, LLM
from crewai_tools import WebsiteSearchTool

from dotenv import load_dotenv
load_dotenv()


llm = LLM(
    model="gpt-4o-mini"
)

tool = WebsiteSearchTool(
    website='https://www.livemint.com/market/stock-market-news/hdfc-bank-q2-results-2025-live-updates-hdfc-quarterly-results-today-net-profit-share-price-q2-fy26-18-september-11760773952136.html'
)

agent = Agent(
    role="Article Summarizer",
    goal="Gather comprehensive information on the article and summarize it in not more than 100 words",
    backstory="You are an article summarizer with a passion for finding information on the web.",
    tools=[tool],
    llm=llm,
    verbose=True
)

task = Task(
    description="Search the article and provide a summary of the article",
    agent=agent,
    expected_output="A comprehensive summary of the article",

)

crew = Crew(
    agents=[agent],
    tasks=[task]
)

crew.kickoff()
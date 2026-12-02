import os
from crewai import Agent, LLM
from crewai_tools import SerperDevTool
from dotenv import load_dotenv

load_dotenv()

serper_api_key = os.getenv("SERPER_API_KEY")
tools = [SerperDevTool()] if (
    serper_api_key
    and not serper_api_key.strip().lower().startswith("your-")
) else []


# LLM configurations - Agent specific config
model = os.getenv("RESEARCH_AGENT_LLM", "groq/openai/gpt-oss-20b")
temperature = float(os.getenv("RESEARCH_AGENT_TEMPERATURE", "0.1"))

llm = LLM(
    model=model,
    temperature=temperature
)

research_specialist_agent = Agent(
    role="Research Specialist",
    goal="Gather comprehensive and accurate information on given topics from multiple sources",
    backstory = (
                "You are an expert research specialist with years of experience in information gathering "
                "and fact-checking. You have a keen eye for reliable sources and can quickly identify the "
                "most relevant and up-to-date information on any topic."
            ),
    llm=llm,
    tools=tools,
    verbose=True,
)

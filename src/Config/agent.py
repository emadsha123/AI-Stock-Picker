from crewai import Agent
from crewai_tools import SerperDevTool
from src.Tools.push_tool import PushNotificationTool
from utils import setup_llm
from crewai import LLM 
import os 

llm = LLM(
    model="azure/RD-gpt-4.1-mini",
    api_key=os.getenv("API_KEY"),  # Or set AZURE_API_KEY
    endpoint=os.getenv("AZURE_ENDPOINT"),
    api_version=os.getenv("API_VERSION")
)


class StockPickerAgents:
    def __init__(self):
        self.llm = llm 

    @property
    def trending_company_finder(self) -> Agent:
        return Agent(
            role="Financial News Analyst that finds trending companies in {sector}",
            goal=(
                "You read the latest news, then find 2-3 companies that are trending "
                "in the news for further research. Always pick new companies. "
                "Don't pick the same company twice."
            ),
            backstory=(
                "You are a market expert with a knack for picking out the most "
                "interesting companies based on latest news.You spot multiple companies"
                " that are trending in the news"
            ),
            llm=self.llm,
            tools=[SerperDevTool()],
            verbose=True,
            memory = True
        )

    @property
    def financial_researcher(self) -> Agent:
        return Agent(
            role="Senior Financial Researcher",
            goal=(
                "Given details of trending companies in the news, you provide "
                "comprehensive analysis of each in a report."
            ),
            backstory=(
                "You are a financial expert with a proven track record of deeply "
                "analyzing hot companies and building comprehensive reports."
            ),
            llm=self.llm,
            tools=[SerperDevTool()],
            verbose=True,
        )

    @property
    def stock_picker(self) -> Agent:
        return Agent(
            role="Stock Picker from Research",
            goal=(
                "Given a list of researched companies with investment potential, you select the best one for investment,"
                "notifying the user and then providing a detailed report. Don't pick the same company twice."
            ),
            backstory=(
                "You're a meticulous, skilled financial analyst with a proven track record of equity selection."
                "You have a talent for synthesizing research and picking the best company for investment."
            ),
            llm=self.llm,
            tools=[PushNotificationTool()],
            verbose=True,
            memory = True
        )

    @property
    def manager(self) -> Agent:
        return Agent(
            role="Manager",
            goal="You are a skilled project manager who can delegate tasks in order to achieve your goal, which is to pick the best company for investment.",
            backstory="You are an experienced and highly effective project manager who can delegate tasks to the right people.",
            llm=self.llm,
            allow_delegation=True,
            verbose=True,
        )

    @property
    def all_agents(self):
        return [
            self.trending_company_finder,
            self.financial_researcher,
            self.stock_picker,
        ]

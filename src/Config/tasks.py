from crewai import Task
from src.schemas import *

class StockPickerTasks:
    def __init__(self, agents):
        self.agents = agents

        self.find_trending_companies = Task(
            description=(
                "Find the top trending companies in the news in {sector} by "
                "searching the latest news. Find new companies that you've not found before."
            ),
            expected_output="A list of trending companies in {sector}",
            agent=self.agents.trending_company_finder,
            output_file="output/trending_companies.json",
            output_pydantic=TrendingCompanyList
        )

        self.research_trending_companies = Task(
            description=(
                "Given a list of trending companies, provide detailed analysis "
                "of each company in a report by searching online."
            ),
            expected_output="A report containing detailed analysis of each company",
            agent=self.agents.financial_researcher,
            context=[self.find_trending_companies],  
            output_file="output/research_report.json",
            output_pydantic=TrendingCompanyResearchList
        )

        self.pick_best_company = Task(
            description=(
                "Analyze the research findings and pick the best company for investment. "
                "Send a push notification to the user with the decision and 1 sentence rationale. "
                "Then respond with a detailed report on why you chose this company, "
                "and which companies were not selected."
            ),
            expected_output=(
                "The chosen company and why it was chosen; "
                "the companies that were not selected and why they were not selected."
            ),
            agent=self.agents.stock_picker,
            context=[self.research_trending_companies],  
            output_file="output/decision.md",
        )

    @property
    def all_tasks(self):
        return [
            self.find_trending_companies,
            self.research_trending_companies,
            self.pick_best_company,
        ]


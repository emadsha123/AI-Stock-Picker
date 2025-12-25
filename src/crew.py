from crewai import Crew, Process
import os
from dotenv import load_dotenv
from crewai.memory import LongTermMemory, ShortTermMemory, EntityMemory
from crewai.memory.storage.rag_storage import RAGStorage
from crewai.memory.storage.ltm_sqlite_storage import LTMSQLiteStorage
from src.Config.agent import StockPickerAgents
from src.Config.tasks import StockPickerTasks
load_dotenv() 

class StockPickerCrew:
    """
    Orchestrates agents, tasks, memory, and execution strategy
    """

    def __init__(self):
        self.agents = StockPickerAgents()
        self.tasks = StockPickerTasks(self.agents)

    @property
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents.all_agents,
            tasks=self.tasks.all_tasks,
            process=Process.hierarchical,
            manager_agent=self.agents.manager,
            verbose=True,
            memory=True,
           
            long_term_memory=LongTermMemory(
                storage=LTMSQLiteStorage(
                    db_path="./memory/long_term_memory_storage.db"
                )
            ),
       
            short_term_memory=ShortTermMemory(
                storage=RAGStorage(

                 embedder_config={
            "provider": "azure",
            "config": {
                "api_key": os.getenv("API_KEY"),
                "api_base": os.getenv("AZURE_ENDPOINT"),
                "api_version": os.getenv("API_VERSION"),
                "deployment_id": os.getenv("EMBEDDING_MODEL_NAME"),
                "model_name": os.getenv("EMBEDDING_MODEL_NAME")
            }
        },
                    type="short_term",
                    path="./memory/"
                )
            ),

            entity_memory=EntityMemory(
                storage=RAGStorage(
                    embedder_config={
            "provider": "azure",
            "config": {
                "api_key": os.getenv("API_KEY"),
                "api_base": os.getenv("AZURE_ENDPOINT"),
                "api_version": os.getenv("API_VERSION"),
                "deployment_id": os.getenv("EMBEDDING_MODEL_NAME"),
                "model_name": os.getenv("EMBEDDING_MODEL_NAME")
            }
        },
                    type="short_term",
                    path="./memory/"
                )
            ),
        )

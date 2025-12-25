import os
import json  
from openai import AzureOpenAI 
from dotenv import load_dotenv 
from langfuse import Langfuse 
load_dotenv() 


def setup_llm():
    client = AzureOpenAI(
        api_version=os.getenv("API_VERSION"),
        azure_endpoint=os.getenv("AZURE_ENDPOINT"),
        api_key=os.getenv("API_KEY"),
        azure_deployment=os.getenv("DEPLOYMENT_NAME")
    )
    return client

def setup_trace():
    langfuse = Langfuse(
        public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
        secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
        host=os.getenv("LANGFUSE_BASE_URL", "https://cloud.langfuse.com")
    )
    return langfuse

def parse_json_response(response):
    response_json = None
    try:
        try:
            print("Trying to directly load the response...")
            response_json = json.loads(response)
        except:
            try:
                print("Trying to load in after extracting it in standard format...")
                response_json = json.loads(response[8:-3])
            except:
                try:
                    print("Trying to load it using eval function")
                    response_json = eval(response)
                except:
                    try:
                        print("Trying to load the response as json Square Braces...")
                        start_idx = response.find('[')
                        end_idx = response.rfind(']') + 1
                        if start_idx != -1 and end_idx != 0:
                            json_str = response[start_idx:end_idx]
                            response_json = json.loads(json_str)
                        else:
                                raise ValueError("No Square Braces Found")
                    except:
                        try:    
                            print("Trying to load the response as json Curly Braces...")
                            response_json = json.loads(response[response.index('{'):response.rindex('}')+1])
                        except:
                            raise Exception("Error in parse_json_response")
    except Exception as e:
        print(response)
        print(f"Error in parse_json_response: {str(e)}")
    return response_json

import os
from pathlib import Path

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))

endpoint = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
agent_name = os.getenv("FOUNDRY_AGENT_NAME", "it-helpdesk-agent")

if not endpoint:
    raise SystemExit("Add FOUNDRY_PROJECT_ENDPOINT to your .env file.")

question = input("Ask the IT Helpdesk Agent: ").strip()
if not question:
    raise SystemExit("Please enter a question.")

with AzureCliCredential() as credential:
    with AIProjectClient(endpoint=endpoint, credential=credential) as project:
        with project.get_openai_client(agent_name=agent_name) as client:
            response = client.responses.create(input=question)

print("\n" + response.output_text)
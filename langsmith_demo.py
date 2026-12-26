
from datetime import datetime, timezone
import os
from uuid import uuid4

from dotenv import load_dotenv
from langsmith import Client

load_dotenv(override=True)

print("=== LANGSMITH CONNECTION TEST ===")

project_name = os.getenv("LANGSMITH_PROJECT")
print("Endpoint:", os.getenv("LANGSMITH_ENDPOINT"))
print("Project:", project_name)
print("API key loaded:", bool(os.getenv("LANGSMITH_API_KEY")))

try:
    client = Client()
    projects = list(client.list_projects(limit=5))

    print("\nSUCCESS! API connection working.")

    for project in projects:
        print("Project found:", project.name)

    if not project_name:
        raise ValueError("LANGSMITH_PROJECT is not set in the .env file.")

    run_id = uuid4()
    start_time = datetime.now(timezone.utc)
    client.create_run(
        id=run_id,
        name="langsmith_demo_test",
        run_type="chain",
        project_name=project_name,
        inputs={"message": "Testing LangSmith trace creation"},
        outputs={"result": "Trace created successfully"},
        start_time=start_time,
        end_time=datetime.now(timezone.utc),
    )
    client.flush()

    print(f"\nTrace submitted to project: {project_name}")
    print(f"Trace ID: {run_id}")

except Exception as error:
    print("\nLANGSMITH TEST FAILED")
    print(repr(error))
    raise

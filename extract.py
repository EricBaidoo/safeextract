import instructor
from instructor.core import InstructorRetryException
from dotenv import load_dotenv
from schemas import IncidentRecord


load_dotenv()
client = instructor.from_provider("groq/openai/gpt-oss-120b")

report = """
Hello, this is Ama at the market.
A big fire started at the Kumasi Central Market on 1 June 2027.
Many shops are burnt and people are hurt. Send help fast!
"""
try:
    record = client.create(
        response_model=IncidentRecord,
        messages=[{"role": "user", "content": f"Extract the incident from this report: \n{report}"}],
        max_retries=0,
    )

    print(record)
except InstructorRetryException as e:
    print("NEEDS HUMAN REVIEW")
    print(e.failed_attempts[-1].exception)
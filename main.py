from crewai import Crew, LLM
from tasks import topic_task, writer_task, web_task
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(
    model="groq/llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY")
)

print("GROQ KEY LOADED:", bool(os.getenv("GROQ_API_KEY")))

# attach LLM
topic_task.agent.llm = llm
writer_task.agent.llm = llm
web_task.agent.llm = llm


# -----------------------------
# USER INPUT
# -----------------------------
user_topic = input("Enter topic you want blog on: ")


# inject input into first task
topic_task.description += f"\n\nUser Topic: {user_topic}"


# -----------------------------
# RUN CREW
# -----------------------------
crew = Crew(
    agents=[topic_task.agent, writer_task.agent, web_task.agent],
    tasks=[topic_task, writer_task, web_task],
    verbose=True
)

result = crew.kickoff()


# -----------------------------
# EXTRACT OUTPUTS
# -----------------------------
topic_output = result.tasks_output[0].raw
html_output = result.tasks_output[2].raw


# -----------------------------
# GENERATE DYNAMIC FILE NAME
# -----------------------------
import json
import re

try:
    data = json.loads(topic_output)
    title = data["title"]
except:
    title = user_topic

file_name = re.sub(r"[^a-zA-Z0-9]+", "_", title.lower()) + ".html"


# -----------------------------
# SAVE HTML
# -----------------------------
with open(file_name, "w", encoding="utf-8") as f:
    f.write(html_output)

print(f"\nHTML Created: {file_name}")
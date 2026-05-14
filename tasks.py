from crewai import Task
from agents import topic_agent, writer_agent, web_designer_agent


# -----------------------------
# 1. Topic Task
# -----------------------------
topic_task = Task(
    description="""
Analyze user input topic and convert it into structured SEO format.

Return ONLY JSON:
{
  "title": "",
  "keyword": ""
}

Do not add explanation.
""",
    expected_output="JSON with title and keyword",
    agent=topic_agent
)


# -----------------------------
# 2. Writer Task
# -----------------------------
writer_task = Task(
    description="""
Write SEO blog using this topic information.

Must output ONLY JSON:

{
  "title": "",
  "sections": [
    {
      "heading": "",
      "content": "",
      "bullets": []
    }
  ]
}

Rules:
- 5–7 sections
- SEO optimized
- Human tone
""",
    expected_output="JSON blog only",
    agent=writer_agent,
    context=[topic_task]
)


# -----------------------------
# 3. Web Task
# -----------------------------
web_task = Task(
    description="""
Convert JSON blog into modern HTML.

Rules:
- ONLY HTML output
- Clean UI (Medium / Notion style)
- Responsive design
- No explanation
""",
    expected_output="HTML only",
    agent=web_designer_agent,
    context=[writer_task]
)
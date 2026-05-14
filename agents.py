from crewai import Agent

topic_agent = Agent(
    role="Topic Analyzer",
    goal="Convert user input into structured SEO topic",
    backstory="Expert SEO and content strategist",
    verbose=True
)

writer_agent = Agent(
    role="Senior Content Writer",
    goal="Generate structured JSON blog content",
    backstory="Expert AI blog writer",
    verbose=True
)

web_designer_agent = Agent(
    role="Senior Web Designer",
    goal="Convert JSON into modern HTML webpage",
    backstory="Expert frontend developer",
    verbose=True
)
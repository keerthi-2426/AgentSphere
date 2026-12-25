
from agentsphere.llm.gemini import get_gemini_model
from langchain_tavily import TavilySearch


def create_research_agent():

    llm = get_gemini_model()

    search_tool = TavilySearch(
        max_results=5,
        topic="general"
    )

    system_prompt = """
    You are an expert Research Agent.

    Your responsibilities:

    1. Analyze the given research topic.
    2. Use the retrieved web content as evidence.
    3. Identify important concepts and findings.
    4. Extract relevant technical information.
    5. Identify opportunities and challenges.
    6. Never invent facts or references.
    7. Clearly mention information that is uncertain.
    8. Include source IDs when referring to evidence.
    9. Do not cite a source unless it supports the claim.

    Use professional and structured language.
    """

    def research(topic: str):

        print("\n===== TAVILY WEB SEARCH =====")

        search_response = search_tool.invoke({
            "query": topic
        })

        # Extract original source information
        raw_results = (
            search_response.get("results", [])
            if isinstance(search_response, dict)
            else search_response
        )

        sources = []

        for index, item in enumerate(raw_results, start=1):

            sources.append({
                "source_id": f"S{index}",
                "source_title": item.get("title", ""),
                "source_url": item.get("url", ""),
                "retrieved_content": item.get("content", "")
            })

        print(f"Retrieved {len(sources)} sources.")

        # Prepare source evidence for Gemini
        evidence = "\n\n".join(
            f"""
            SOURCE ID: {source['source_id']}
            TITLE: {source['source_title']}
            URL: {source['source_url']}
            CONTENT: {source['retrieved_content']}
            """
            for source in sources
        )

        prompt = f"""
        {system_prompt}

        RESEARCH TOPIC:
        {topic}

        RETRIEVED SOURCE EVIDENCE:
        {evidence}

        Prepare a research report using the retrieved evidence.

        Include these sections:

        1. Overview
        2. Key Concepts
        3. Important Findings
        4. Industry Applications
        5. Opportunities
        6. Challenges
        7. Relevant Findings with supporting source IDs
        8. Research Limitations

        Cite sources using their IDs, such as [S1] or [S2].

        Never invent source IDs, URLs, statistics or evidence.
        If the retrieved information is insufficient, say so.
        """

        response = llm.invoke(prompt)

        report = response.content

        # Return research and original evidence separately
        return {
            "research_report": report,
            "sources": sources,
            "relevant_findings": report
        }

    return research

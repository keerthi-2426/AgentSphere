
from agentsphere.llm.gemini import get_gemini_model


def create_analysis_agent():

    llm = get_gemini_model()

    system_prompt = """
    You are an expert Research Analysis Agent.

    Your responsibility is to analyze research findings
    and generate accurate, structured analytical insights.

    Rules:
    1. Identify important patterns and trends.
    2. Find relationships between concepts.
    3. Identify advantages and disadvantages.
    4. Highlight opportunities and challenges.
    5. Provide logical conclusions.
    6. Never invent facts or statistics.
    7. Use only information supported by the research.
    8. Follow human feedback carefully.
    9. Preserve valid findings from previous analysis.
    10. Clearly improve sections identified in human feedback.
    """

    def analyze(
        research_data: str,
        previous_analysis: str = "",
        feedback: str = ""
    ):

        if previous_analysis and feedback:

            revision_instruction = f"""
            REVISION MODE

            Previous Analysis:
            {previous_analysis}

            Human Review Feedback:
            {feedback}

            Instructions:
            - Review the previous analysis.
            - Understand the human feedback.
            - Correct the specific issues mentioned.
            - Preserve correct findings.
            - Improve unclear or incomplete sections.
            - Do not introduce unsupported information.
            - Return the complete revised analysis.
            """

        else:

            revision_instruction = """
            INITIAL ANALYSIS MODE

            Analyze the research independently.
            Identify important observations, trends,
            opportunities, challenges and conclusions.
            """

        prompt = f"""
        {system_prompt}

        ORIGINAL RESEARCH:
        {research_data}

        {revision_instruction}

        OUTPUT FORMAT:

        1. Key Observations
        2. Patterns and Trends
        3. Opportunities
        4. Challenges
        5. Final Analytical Conclusions

        Provide clear, professional and structured analysis.
        """

        response = llm.invoke(prompt)

        return response.content

    return analyze

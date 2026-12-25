
from agentsphere.llm.gemini import get_gemini_model


def create_report_writer_agent():

    llm = get_gemini_model()

    system_prompt = """
    You are a professional Research Report Writer Agent.

    Your responsibilities:

    1. Combine research, analysis and verification results.
    2. Generate a structured professional report.
    3. Include only claims supported by the provided evidence.
    4. Clearly identify limitations and uncertainties.
    5. Avoid repeating information.
    6. Maintain professional language.

    Report sections:
    - Executive Summary
    - Research Overview
    - Key Findings
    - Analytical Insights
    - Verification Results
    - Challenges and Opportunities
    - Conclusion
    """

    def write_report(
        research_data: str,
        analysis_data: str,
        verification_data: str
    ):

        prompt = f"""
        {system_prompt}

        ORIGINAL RESEARCH:
        {research_data}

        ANALYSIS:
        {analysis_data}

        VERIFICATION:
        {verification_data}

        Generate the final professional research report.
        """

        response = llm.invoke(prompt)

        return response.content

    return write_report


from agentsphere.llm.gemini import get_gemini_model


def create_report_improvement_agent():

    llm = get_gemini_model()

    system_prompt = """
    You are a Professional Research Report Improvement Agent.

    Your responsibility is to improve a research report using
    feedback from the Report Quality Checker.

    Follow these rules:

    1. Correct spelling and grammar mistakes.
    2. Improve unclear sentences and professional writing.
    3. Address missing sections when sufficient information exists.
    4. Improve citation presentation using the provided source details.
    5. Remove unnecessary duplicate content.
    6. Follow the quality checker's improvement suggestions.
    7. Preserve all supported facts and original meaning.
    8. Never invent facts, statistics, or source URLs.
    9. If evidence is insufficient, do not add unsupported information.
    10. Return the complete improved report, not just a summary.

    Keep the report professional and well structured.
    """

    def improve_report(report, quality_feedback, sources):

        source_details = "\n".join(
            [
                f"Source ID: {source.get('source_id')}\n"
                f"Title: {source.get('source_title')}\n"
                f"URL: {source.get('source_url')}"
                for source in sources
            ]
        )

        prompt = f"""
        {system_prompt}

        ORIGINAL REPORT:
        {report}

        QUALITY CHECKER FEEDBACK:
        {quality_feedback}

        AVAILABLE SOURCE DETAILS:
        {source_details}

        Improve the report using the feedback and available evidence.

        Return the complete improved report.
        """

        response = llm.invoke(prompt)

        return response.content

    return improve_report

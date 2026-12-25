
from pydantic import BaseModel, Field
from agentsphere.llm.gemini import get_gemini_model


class QualityResult(BaseModel):

    spelling_errors: list[str] = Field(
        description="Spelling mistakes found"
    )

    grammar_issues: list[str] = Field(
        description="Grammar mistakes found"
    )

    missing_sections: list[str] = Field(
        description="Required sections missing from the report"
    )

    citation_issues: list[str] = Field(
        description="Incorrect or missing source citations"
    )

    duplicate_content: list[str] = Field(
        description="Repeated or redundant content"
    )

    improvement_suggestions: list[str] = Field(
        description="Suggestions to improve report quality"
    )

    overall_summary: str


def create_report_quality_agent():

    llm = get_gemini_model()

    structured_llm = llm.with_structured_output(
        QualityResult
    )

    system_prompt = """
    You are a Professional Report Quality Checker.

    Review the final research report carefully.

    Check the following:

    1. Spelling mistakes.
    2. Grammar and sentence structure.
    3. Missing report sections.
    4. Citation formatting and source references.
    5. Repeated or duplicate content.
    6. Professional writing quality.

    Rules:

    - Do not invent errors.
    - Do not change the meaning of the report.
    - Identify actual issues only.
    - Do not claim a citation is valid merely because
      it has a source ID.
    - Return clear and actionable suggestions.
    """

    def check_quality(report: str):

        prompt = f"""
        {system_prompt}

        REQUIRED SECTIONS:
        - Executive Summary
        - Research Overview
        - Key Findings
        - Analytical Insights
        - Verification Results
        - Challenges and Opportunities
        - Conclusion

        REPORT TO REVIEW:

        {report}

        Examine the report and return the quality assessment
        using the required structured output.
        """

        result = structured_llm.invoke(prompt)

        if hasattr(result, "model_dump"):
            return result.model_dump()

        return result

    return check_quality


from typing import Literal
from pydantic import BaseModel, Field

from agentsphere.llm.gemini import get_gemini_model


# 1. Structure for individual claim verification
class ClaimAssessment(BaseModel):

    claim: str = Field(
        description="The analytical claim being verified"
    )

    classification: Literal[
        "Supported",
        "Partially Supported",
        "Unsupported"
    ]

    evidence: str = Field(
        description="Evidence from the original research sources"
    )

    source_ids: list[str] = Field(
        description="Source IDs supporting this assessment"
    )

    explanation: str = Field(
        description="Reason for the classification"
    )


# 2. Complete verification output structure
class VerificationResult(BaseModel):

    supported_claims: list[ClaimAssessment]

    partially_supported_claims: list[ClaimAssessment]

    unsupported_claims: list[ClaimAssessment]

    contradictions: list[str]

    overall_summary: str


# 3. Create Verification Agent
def create_verification_agent():

    llm = get_gemini_model()

    structured_llm = llm.with_structured_output(
        VerificationResult
    )

    system_prompt = """
    You are an expert Evidence-Based Verification Agent.

    YOUR RESPONSIBILITIES:

    1. Compare analytical claims against original research.
    2. Check claims against retrieved source content.
    3. Identify unsupported claims.
    4. Identify partially supported claims.
    5. Detect contradictions.
    6. Identify exaggerated conclusions.
    7. Highlight missing evidence.
    8. Never invent facts or references.

    VERIFICATION RULES:

    - Original retrieved sources are the primary evidence.
    - The research summary is not independent proof.
    - Check whether the source content actually supports
      each important claim.
    - Use only source IDs that exist in the supplied sources.
    - Do not invent source IDs.
    - A source title or URL alone is not sufficient evidence.
    - If evidence is insufficient, do not mark the claim
      as Supported.
    - If sources disagree, identify the contradiction.
    - Do not claim external facts are verified unless
      the retrieved evidence supports them.

    CLASSIFICATION:

    Supported:
    The source content directly supports the claim.

    Partially Supported:
    Some parts of the claim are supported, but other
    parts lack sufficient evidence.

    Unsupported:
    No sufficient evidence supports the claim.

    DECISION RULES:

    - If all claims are supported, status is PASSED.
    - If partially supported claims exist, status is
      NEEDS_REVISION.
    - If unsupported claims exist, status is NEEDS_REVISION.
    - If contradictions exist, status is NEEDS_REVISION.
    """

    # 4. Verification function
    def verify(
        research_data: str,
        analysis_data: str,
        sources: list = None
    ):

        sources = sources or []

        # Format original source evidence
        source_evidence = "\n\n".join(
            f"""
            SOURCE ID: {source.get('source_id', '')}

            TITLE:
            {source.get('source_title', '')}

            URL:
            {source.get('source_url', '')}

            RETRIEVED CONTENT:
            {source.get('retrieved_content', '')}
            """
            for source in sources
        )

        if not source_evidence:
            source_evidence = "No original sources were provided."

        print("\n===== SOURCE-BASED VERIFICATION =====")
        print("Sources available:", len(sources))

        # 5. Create verification prompt
        prompt = f"""
        {system_prompt}

        ORIGINAL RESEARCH REPORT:
        {research_data}

        ANALYSIS RESULTS:
        {analysis_data}

        ORIGINAL RETRIEVED SOURCES:
        {source_evidence}

        TASK:

        Verify every important claim in the analysis.

        For each claim:

        1. Identify the claim.
        2. Find supporting evidence in the original sources.
        3. Identify the relevant source IDs.
        4. Classify the claim.
        5. Explain your decision.

        Also identify contradictions between the analysis
        and the original source evidence.

        Return the result using the required structured schema.
        """

        # 6. Get structured verification result
        result = structured_llm.invoke(prompt)

        if hasattr(result, "model_dump"):
            data = result.model_dump()
        else:
            data = result

        # 7. Determine verification status using Python
        needs_revision = (
            bool(data["partially_supported_claims"])
            or bool(data["unsupported_claims"])
            or bool(data["contradictions"])
        )

        status = (
            "NEEDS_REVISION"
            if needs_revision
            else "PASSED"
        )

        
        # 8. Generate clean, structured verification report

        def format_claims(claims):
            if not claims:
                return "No claims in this category."

            formatted = []

            for index, claim in enumerate(claims, start=1):
                source_ids = ", ".join(claim["source_ids"]) or "None"

                formatted.append(
                    f"""
### {index}. {claim["claim"]}

- **Classification:** {claim["classification"]}
- **Evidence:** {claim["evidence"]}
- **Sources:** {source_ids}
- **Explanation:** {claim["explanation"]}
"""
                )

            return "\n".join(formatted)

        supported_text = format_claims(data["supported_claims"])
        partial_text = format_claims(data["partially_supported_claims"])
        unsupported_text = format_claims(data["unsupported_claims"])

        contradictions = (
            "\n".join(
                f"- {item}" for item in data["contradictions"]
            )
            if data["contradictions"]
            else "No contradictions identified."
        )

        report = f"""
# Verification Report

## 1. Supported Claims

{supported_text}

## 2. Partially Supported Claims

{partial_text}

## 3. Unsupported Claims

{unsupported_text}

## 4. Contradictions

{contradictions}

## 5. Overall Verification Summary

{data["overall_summary"]}

---

## 6. Final Verification Status

**{status}**
VERIFICATION_STATUS: {status}
"""

        print("\n===== VERIFICATION STATUS =====")
        print(status)

        return report
    
    return verify

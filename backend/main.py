
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command

from agentsphere.orchestrator.graph import build_graph


def main():

    with SqliteSaver.from_conn_string(
        "agentsphere_checkpoints.sqlite"
    ) as checkpointer:

        app = build_graph(checkpointer)

        # Initial workflow state
        initial_state = {
            "topic": "Applications of Agentic AI in the Software Industry",
            "revision_count": 0
        }

        # Use a fresh thread ID for every new test
        config = {
            "configurable": {
                "thread_id": "agentsphere-reliability-test-002"
            }
        }

        print("\n===== AGENTSPHERE WORKFLOW STARTED =====")

        # Start workflow
        workflow_result = app.invoke(
            initial_state,
            config=config
        )

        # Human approval and revision loop
        while workflow_result.get("__interrupt__"):

            interrupt_data = workflow_result["__interrupt__"][0].value

            print("\n===== HUMAN APPROVAL REQUIRED =====")
            print(interrupt_data.get("verification", ""))

            decision = input(
                "\nApprove the report? (yes/no): "
            ).strip().lower()

            if decision == "yes":

                resume_data = {
                    "approved": True
                }

            else:

                feedback = input(
                    "Enter your feedback: "
                ).strip()

                resume_data = {
                    "approved": False,
                    "feedback": feedback
                }

            workflow_result = app.invoke(
                Command(resume=resume_data),
                config=config
            )

        # Display final results
        print("\n===== FINAL RESULT =====")

        if workflow_result.get("approved"):

            print("\n===== FINAL REPORT =====")

            print(
                workflow_result.get(
                    "final_report",
                    "No final report found."
                )
            )

            # Quality Checker results
            print("\n===== REPORT QUALITY CHECK =====")

            print(
                "Quality Status:",
                workflow_result.get(
                    "quality_status",
                    "Not available"
                )
            )

            print(
                "Improvement Status:",
                workflow_result.get(
                    "improvement_status",
                    "Not available"
                )
            )

            quality = workflow_result.get(
                "quality_check",
                {}
            )

            categories = [
                "spelling_errors",
                "grammar_issues",
                "missing_sections",
                "citation_issues",
                "duplicate_content",
                "improvement_suggestions"
            ]

            for category in categories:

                issues = quality.get(category, [])

                print(
                    f"\n{category.replace('_', ' ').title()}:"
                )

                if issues:
                    for issue in issues:
                        print("-", issue)
                else:
                    print("None")

            print(
                "\nOverall Summary:",
                quality.get(
                    "overall_summary",
                    "Not available"
                )
            )

        else:

            print("\nReport was not approved.")

            print(
                "Feedback:",
                workflow_result.get("feedback", "")
            )

        print("\n===== WORKFLOW COMPLETED =====")


if __name__ == "__main__":
    main()

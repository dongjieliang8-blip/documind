"""DocuMind Agent 5: Documentation Auditor."""
from .base import BaseAgent


class AuditorAgent(BaseAgent):
    """Validates documentation accuracy against code, checks completeness, identifies gaps."""

    def __init__(self, config):
        super().__init__(config, "Auditor")

    async def audit(self, documentation: dict, scan_report: dict) -> dict:
        """Audit documentation against codebase analysis.

        Args:
            documentation: Output from WriterAgent (generated docs)
            scan_report: Output from ScannerAgent (codebase analysis)
        """
        system_prompt = """You are a documentation quality auditor. Validate generated documentation against the actual codebase analysis.

Check for:
1. Accuracy: Do documented APIs match actual code signatures?
2. Completeness: Are all public APIs, classes, and config options documented?
3. Consistency: Is terminology and formatting consistent across documents?
4. Correctness: Are code examples valid and functional?
5. Gaps: What is missing from the documentation?

Output JSON format:
{
    "accuracy_score": 0-100,
    "completeness_score": 0-100,
    "consistency_score": 0-100,
    "overall_score": 0-100,
    "verdict": "PASS/NEEDS_REVISION/FAIL",
    "issues": [
        {
            "type": "accuracy/completeness/consistency/correctness",
            "severity": "critical/high/medium/low",
            "location": "document and section",
            "description": "issue description",
            "suggestion": "how to fix"
        }
    ],
    "missing_documentation": [
        {
            "item": "API/class/config that is not documented",
            "file": "source file path",
            "priority": "high/medium/low"
        }
    ],
    "terminology_issues": [
        {
            "term": "inconsistent term",
            "variants": ["variant1", "variant2"],
            "recommendation": "standardized form"
        }
    ],
    "summary": "audit summary",
    "recommendation": "overall recommendation"
}"""

        user_prompt = f"""Audit the following documentation against the codebase analysis.

Codebase Analysis (ground truth):
{scan_report}

Generated Documentation:
{documentation}

Perform a thorough audit checking accuracy, completeness, consistency, and correctness. Identify all gaps and issues."""

        return await self.call_llm(system_prompt, user_prompt)

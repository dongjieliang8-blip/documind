"""DocuMind Agent 2: Documentation Writer."""
from .base import BaseAgent


class WriterAgent(BaseAgent):
    """Generates comprehensive documentation (API docs, README, architecture guides, changelogs)."""

    def __init__(self, config):
        super().__init__(config, "Writer")

    async def generate(self, scan_report: dict, doc_type: str = "all", language: str = "zh") -> dict:
        """Generate documentation based on scan results.

        Args:
            scan_report: Output from ScannerAgent
            doc_type: One of 'api', 'readme', 'architecture', 'changelog', 'all'
            language: Target language 'zh' or 'en'
        """
        system_prompt = """You are a technical documentation expert. Generate comprehensive documentation based on the codebase analysis.

Output JSON format:
{
    "readme": "full README.md content in markdown",
    "api_docs": [
        {
            "module": "module name",
            "content": "API documentation in markdown"
        }
    ],
    "architecture_guide": "architecture overview document in markdown",
    "changelog": "changelog document following Keep a Changelog format",
    "docs_generated": ["list of generated document types"],
    "word_count": N,
    "coverage": "percentage of codebase documented"
}"""

        language_instruction = "Write all documentation in Chinese (zh)." if language == "zh" else "Write all documentation in English (en)."

        user_prompt = f"""Generate comprehensive documentation for this codebase.

{language_instruction}

Requested documentation type: {doc_type}

Codebase Analysis:
{scan_report}

Generate well-structured, accurate documentation including:
1. README with project overview, installation, usage, and examples
2. API documentation for all public interfaces
3. Architecture guide explaining design patterns and data flow
4. Changelog with semantic versioning"""

        return await self.call_llm(system_prompt, user_prompt)

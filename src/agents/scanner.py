"""DocuMind Agent 1: Codebase Scanner."""
from pathlib import Path
from .base import BaseAgent


class ScannerAgent(BaseAgent):
    """Scans codebase, extracts API signatures, class hierarchies, configuration options."""

    def __init__(self, config):
        super().__init__(config, "Scanner")

    async def scan(self, codebase_path: str, project_context: str = "") -> dict:
        """Scan the codebase and extract structural information."""
        code_files = self._collect_code_files(codebase_path)

        system_prompt = """You are a codebase analysis expert. Analyze the given source code files and extract structural information.

Output JSON format:
{
    "api_signatures": [
        {
            "name": "function/method name",
            "type": "function/method/class",
            "file": "path",
            "signature": "full signature with parameters",
            "return_type": "return type if detectable",
            "docstring": "existing docstring if any",
            "decorators": ["decorator1", "decorator2"]
        }
    ],
    "class_hierarchy": [
        {
            "name": "ClassName",
            "file": "path",
            "bases": ["BaseClass1", "BaseClass2"],
            "methods": ["method1", "method2"],
            "attributes": ["attr1", "attr2"],
            "docstring": "class docstring"
        }
    ],
    "config_options": [
        {
            "name": "config_key",
            "file": "path",
            "type": "env/config/dataclass",
            "default": "default_value",
            "description": "inferred purpose"
        }
    ],
    "modules": ["module1", "module2"],
    "entry_points": ["main function paths"],
    "dependencies": ["external package1", "external package2"],
    "summary": "one-line project summary"
}"""

        user_prompt = f"""Analyze this codebase and extract all structural information for documentation generation.

Project context: {project_context}

Source code files:
{code_files}

Extract API signatures, class hierarchies, configuration options, and module structure."""

        return await self.call_llm(system_prompt, user_prompt)

    def _collect_code_files(self, codebase_path: str) -> str:
        """Collect and concatenate code files from the given path."""
        path = Path(codebase_path)
        collected = []
        extensions = {".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".go", ".rs", ".yaml", ".yml", ".toml", ".json", ".md"}

        if path.is_file():
            collected.append(f"--- {path.name} ---\n{path.read_text(encoding='utf-8')}")
        elif path.is_dir():
            for file in sorted(path.rglob("*")):
                if file.is_file() and file.suffix in extensions and ".git" not in str(file):
                    try:
                        content = file.read_text(encoding="utf-8")
                        collected.append(f"--- {file.relative_to(path)} ---\n{content}")
                    except (UnicodeDecodeError, PermissionError):
                        continue

        # Truncate if too large
        full_text = "\n\n".join(collected)
        if len(full_text) > 60000:
            full_text = full_text[:60000] + "\n... [truncated]"
        return full_text

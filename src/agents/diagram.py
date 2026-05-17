"""DocuMind Agent 3: Diagram Generator."""
from .base import BaseAgent


class DiagramAgent(BaseAgent):
    """Creates architecture diagrams (Mermaid/PlantUML), data flow diagrams, sequence diagrams."""

    def __init__(self, config):
        super().__init__(config, "Diagram")

    async def generate(self, scan_report: dict, diagram_types: str = "all") -> dict:
        """Generate diagrams based on codebase analysis.

        Args:
            scan_report: Output from ScannerAgent
            diagram_types: One of 'architecture', 'dataflow', 'sequence', 'class', 'all'
        """
        system_prompt = """You are a software architecture diagram expert. Create Mermaid diagrams based on the codebase analysis.

Output JSON format:
{
    "architecture_diagram": "Mermaid graph/flowchart code",
    "dataflow_diagram": "Mermaid flowchart showing data flow",
    "sequence_diagram": "Mermaid sequence diagram of key interactions",
    "class_diagram": "Mermaid class diagram of core entities",
    "diagrams_generated": ["list of generated diagram types"],
    "mermaid_files": [
        {
            "name": "diagram_name.mmd",
            "content": "Mermaid diagram source code",
            "description": "what this diagram shows"
        }
    ]
}"""

        user_prompt = f"""Create comprehensive architecture diagrams for this codebase.

Codebase Analysis:
{scan_report}

Requested diagram types: {diagram_types}

Generate Mermaid diagrams for:
1. Architecture overview - show main components and their relationships
2. Data flow - show how data moves through the system
3. Sequence diagram - show key interaction flows between components
4. Class diagram - show core classes and their relationships

Use proper Mermaid syntax. Each diagram should be clear, accurate, and informative."""

        return await self.call_llm(system_prompt, user_prompt)

"""DocuMind Agent 4: Documentation Translator."""
from .base import BaseAgent


class TranslatorAgent(BaseAgent):
    """Translates documentation between languages (Chinese/English), ensures consistency."""

    def __init__(self, config):
        super().__init__(config, "Translator")

    async def translate(self, documentation: dict, source_lang: str = "en", target_lang: str = "zh") -> dict:
        """Translate documentation between languages while preserving formatting.

        Args:
            documentation: Output from WriterAgent or DiagramAgent
            source_lang: Source language code ('en' or 'zh')
            target_lang: Target language code ('en' or 'zh')
        """
        system_prompt = """You are a technical documentation translator specializing in software engineering terminology. Translate between Chinese and English while:

1. Preserving all markdown formatting, code blocks, and technical syntax
2. Keeping code examples, variable names, and API signatures unchanged
3. Translating technical terms accurately using industry-standard translations
4. Maintaining consistent terminology throughout the document
5. Preserving Mermaid diagram syntax (only translate labels/text within diagrams)

Output JSON format:
{
    "translated_readme": "translated README content",
    "translated_api_docs": [
        {
            "module": "module name",
            "content": "translated API documentation"
        }
    ],
    "translated_architecture_guide": "translated architecture guide",
    "translated_changelog": "translated changelog",
    "terminology_glossary": [
        {
            "source": "original term",
            "target": "translated term",
            "context": "usage context"
        }
    ],
    "translation_quality": "high/medium/low",
    "notes": "any translation notes or ambiguities"
}"""

        lang_pair = f"{source_lang} -> {target_lang}"
        if source_lang == "en" and target_lang == "zh":
            direction_instruction = "Translate from English to Chinese. Use standard Chinese software engineering terminology."
        elif source_lang == "zh" and target_lang == "en":
            direction_instruction = "Translate from Chinese to English. Use standard English software engineering terminology."
        else:
            direction_instruction = f"Translate from {source_lang} to {target_lang}."

        user_prompt = f"""Translate the following documentation.

Direction: {lang_pair}
Instruction: {direction_instruction}

Documentation to translate:
{documentation}

Provide accurate, professional translation while preserving all technical formatting and code blocks."""

        return await self.call_llm(system_prompt, user_prompt)

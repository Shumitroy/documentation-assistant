"""
Main LangChain agent for Documentation Assistant.
"""

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

from src.config import settings
from src.logger import setup_logger
from src.prompts import (
    CODE_DOC_PROMPT,
    MEETING_SUMMARY_PROMPT,
    RAW_NOTES_PROMPT,
    EVALUATION_PROMPT,
)

logger = setup_logger()


class DocumentationAssistant:
    """
    Documentation assistant using LangChain.

    Supports:
    - code documentation
    - meeting summary
    - raw notes documentation
    - output quality evaluation
    """

    def __init__(self):
        """
        Initialize assistant with selected provider.
        """
        self.provider = settings.LLM_PROVIDER.lower()
        self.parser = StrOutputParser()
        self.llm = self._load_llm()

        logger.info(
            f"DocumentationAssistant initialized with provider: {self.provider}"
        )

    def _load_llm(self):
        """
        Load selected LLM provider.

        Returns:
            LLM object or None for mock mode.
        """

        if self.provider == "mock":
            logger.info("Running in mock mode")
            return None

        if self.provider == "groq":
            if not settings.GROQ_API_KEY:
                raise ValueError("GROQ_API_KEY is missing in .env")

            return ChatGroq(
                model=settings.GROQ_MODEL,
                temperature=0.2,
                api_key=settings.GROQ_API_KEY,
            )

        raise ValueError(
            "Unsupported LLM_PROVIDER. Use 'mock' or 'groq'."
        )

    def _get_prompt_template(self, use_case: str) -> str:
        """
        Select prompt based on use case.

        Args:
            use_case (str): code, meeting, or notes.

        Returns:
            str: Prompt template.
        """

        prompt_map = {
            "code": CODE_DOC_PROMPT,
            "meeting": MEETING_SUMMARY_PROMPT,
            "notes": RAW_NOTES_PROMPT,
        }

        if use_case not in prompt_map:
            raise ValueError("Invalid use case. Choose: code, meeting, or notes.")

        return prompt_map[use_case]

    def _generate_mock_documentation(self, use_case: str) -> str:
        """
        Generate mock documentation when no API is used.
        """

        if use_case == "code":
            return """
# README

## Overview
Generated from source code.

## Functions
- Example function

## Limitations
Prototype output.
"""

        if use_case == "meeting":
            return """
# Meeting Summary

## Objective
Discuss project architecture.

## Action Items
- Implement agent
- Prepare examples
"""

        if use_case == "notes":
            return """
# Structured Documentation

## Background
Generated from raw notes.

## Proposed Solution
Prototype system.
"""

        return "Unknown use case."

    def generate_documentation(
        self,
        input_text: str,
        use_case: str
    ) -> str:
        """
        Generate documentation using LangChain or mock mode.
        """

        if not input_text.strip():
            raise ValueError("Input text cannot be empty.")

        logger.info(f"Generating documentation for use case: {use_case}")

        if self.provider == "mock":
            return self._generate_mock_documentation(use_case)

        prompt_template = self._get_prompt_template(use_case)

        prompt = ChatPromptTemplate.from_template(prompt_template)

        chain = prompt | self.llm | self.parser

        return chain.invoke(
            {
                "input_text": input_text
            }
        )

    def evaluate_output(
        self,
        input_text: str,
        generated_doc: str
    ) -> str:
        """
        Evaluate generated documentation.
        """

        logger.info("Evaluating generated documentation")

        if self.provider == "mock":
            return """
Accuracy: 5/5
Completeness: 4/5
Helpfulness: 5/5
Clarity: 5/5

Strengths:
- Structured output

Weaknesses:
- Mock response

Suggestions:
- Connect to real LLM
"""

        prompt = ChatPromptTemplate.from_template(EVALUATION_PROMPT)

        chain = prompt | self.llm | self.parser

        return chain.invoke(
            {
                "input_text": input_text,
                "generated_doc": generated_doc,
            }
        )

    def run(
        self,
        input_text: str,
        use_case: str
    ) -> dict:
        """
        Run documentation generation and evaluation.
        """

        try:
            generated_doc = self.generate_documentation(
                input_text=input_text,
                use_case=use_case
            )

            evaluation = self.evaluate_output(
                input_text=input_text,
                generated_doc=generated_doc
            )

            return {
                "generated_documentation": generated_doc,
                "evaluation": evaluation,
            }

        except Exception as error:
            logger.exception("Agent execution failed")

            return {
                "generated_documentation": "",
                "evaluation": "",
                "error": str(error),
            }
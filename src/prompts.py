"""
Prompt templates for documentation generation and evaluation.
"""

CODE_DOC_PROMPT = """
You are a senior software documentation engineer.

Convert the following code into professional documentation.

Include:
- Project overview
- Main functions/classes
- Inputs and outputs
- Example usage
- Limitations

Code:

{input_text}
"""


MEETING_SUMMARY_PROMPT = """
You are an expert technical assistant.

Convert the following meeting transcript into a structured summary.

Include:
- Meeting objective
- Key discussion points
- Decisions made
- Action items
- Risks or blockers

Transcript:

{input_text}
"""


RAW_NOTES_PROMPT = """
You are a technical writer.

Convert the following raw notes into structured documentation.

Include:
- Title
- Background
- Problem statement
- Proposed solution
- Important details
- Open questions

Raw notes:

{input_text}
"""


EVALUATION_PROMPT = """
You are a strict documentation evaluator.

Evaluate the generated documentation.

Score:

Accuracy: 1-5
Completeness: 1-5
Helpfulness: 1-5
Clarity: 1-5

Mention:
- Strengths
- Weaknesses
- Suggestions

Original input:

{input_text}

Generated documentation:

{generated_doc}
"""
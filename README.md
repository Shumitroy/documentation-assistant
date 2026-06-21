# 📝 Generative AI Documentation Assistant

![Python](https://img.shields.io/badge/Python-3.12-blue)
![LangChain](https://img.shields.io/badge/LangChain-Agent_Framework-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-red)
![Groq](https://img.shields.io/badge/Groq-LLM-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

A research-oriented Generative AI application that automatically creates structured documentation from different types of unstructured inputs.

The project uses **LangChain**, **Groq LLM**, and **Streamlit** to provide an interactive interface for generating and evaluating documentation quality.


# 📝 Generative AI Documentation Assistant

A research-oriented Generative AI application that automatically creates structured documentation from different types of unstructured inputs.

The project uses **LangChain**, **Groq LLM**, and **Streamlit** to provide an interactive interface for generating and evaluating documentation quality.

---

## 🚀 Overview

Documentation is often time-consuming and difficult to maintain. This project explores how Large Language Models (LLMs) can automate documentation workflows.

The assistant currently supports three use cases:

1. **Code → README / API Documentation**
2. **Meeting Transcript → Meeting Summary**
3. **Raw Notes → Structured Documentation**

In addition to generating documentation, the system performs a self-evaluation step to assess the quality of the generated output.

> **Note:** This repository is a research prototype and is intended for experimentation and portfolio purposes rather than production deployment.

---

## ✨ Features

### 📄 Documentation Generation

- Convert Python code into README and API documentation.
- Summarize meeting transcripts into concise meeting notes.
- Transform raw notes into structured technical documentation.

### 🧠 LLM Orchestration

- LangChain-based architecture.
- Groq integration for fast inference.
- Provider abstraction for future support of OpenAI, Gemini, or Anthropic.

### 📊 Quality Evaluation

The assistant evaluates generated outputs according to:

- Accuracy
- Completeness
- Helpfulness
- Clarity

### 🌐 User Interface

- Streamlit web application
- File upload support
- Manual text input
- Download generated documentation
- Download evaluation reports

### ⚙️ Engineering Features

- Modular architecture
- Environment variable configuration
- Logging support
- Error handling
- Example datasets and outputs

---

## 🏗 Architecture

```text
                User
                  │
                  ▼
           Streamlit Interface
                  │
                  ▼
       Documentation Assistant
                  │
                  ▼
              LangChain
                  │
                  ▼
               Groq LLM
                  │
        ┌─────────┴─────────┐
        ▼                   ▼
Documentation         Evaluation Chain
 Generation                 │
        │                   │
        └─────────┬─────────┘
                  ▼
              Final Output
```

---

## 📂 Project Structure

```text
documentation-assistant/
│
├── app.py
├── agent.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── data/
│   ├── sample_code.py
│   ├── meeting_transcript.txt
│   └── raw_notes.txt
│
├── outputs/
│   ├── code_readme_output.md
│   ├── meeting_summary_output.md
│   └── structured_docs_output.md
│
├── logs/
│
└── src/
    ├── __init__.py
    ├── config.py
    ├── logger.py
    ├── prompts.py
    └── utils.py
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your_username/documentation-assistant.git

cd documentation-assistant
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
LLM_PROVIDER=groq

GROQ_API_KEY=your_groq_api_key

GROQ_MODEL=llama-3.1-8b-instant
```

---

## ▶️ Running the Application

Start Streamlit:

```bash
streamlit run app.py
```

Open:

```
http://localhost:8501
```

and upload:

- Python source code
- Meeting transcripts
- Raw notes

to generate documentation and quality evaluation reports.

---

## 🖼 Application Preview

### 🏠 Home Interface

![Home Interface](assets/app_home.png)

---

### 📄 Code Documentation - Input Screen

![Code Documentation Input](assets/code_documentation.png)

---

### 📄 Code Documentation - Generated Output

![Code Documentation Output](assets/code_output.png)

---

### 📝 Meeting Summary

![Meeting Summary](assets/meeting_summary.png)

---

### 📚 Structured Documentation from Raw Notes

![Structured Documentation](assets/raw_notes.png)
## Streamlit Interface

The application provides a user-friendly Streamlit interface for:

- Uploading code files, meeting transcripts, or raw notes
- Generating structured documentation
- Performing automatic quality evaluation
- Downloading generated reports

---

## 📁 Example Inputs

The repository contains example input files inside the `data/` directory.

### Example 1: Code Documentation

```text
data/sample_code.py
```

### Example 2: Meeting Transcript

```text
data/meeting_transcript.txt
```

### Example 3: Raw Notes

```text
data/raw_notes.txt
```

---

## 📄 Example Outputs

Generated outputs are stored in the `outputs/` directory.

```text
outputs/code_readme_output.md

outputs/meeting_summary_output.md

outputs/structured_docs_output.md
```

These files demonstrate how the system transforms unstructured information into structured documentation.

---

## 📊 Evaluation Metrics

The assistant performs a self-evaluation step after generating documentation.

Current evaluation criteria include:

| Metric | Purpose |
|----------|----------|
| Accuracy | Measures factual correctness |
| Completeness | Checks whether important information is covered |
| Helpfulness | Evaluates practical usefulness |
| Clarity | Measures readability and organization |

The evaluation chain also provides:

- Strengths
- Weaknesses
- Suggestions for improvement

---

## 🧪 Lessons Learned

During this project, several important concepts were explored:

- Prompt engineering with multiple use cases
- LangChain chain composition
- Provider abstraction and modular design
- Streamlit application development
- Logging and error handling
- LLM output evaluation
- Environment variable management
- Building research-oriented GenAI applications

---

## 🧠 Engineering Highlights

This project demonstrates:

- Prompt engineering for multiple use cases
- LangChain chain composition
- LLM provider abstraction
- Environment variable management
- Modular software design
- Logging and error handling
- Self-evaluation of generated outputs
- Streamlit application development
- Example dataset management


---

## 🔮 Future Improvements

Potential future extensions include:

### Retrieval-Augmented Generation (RAG)

Allow documentation generation over large repositories and multiple files.

### Docker Support

Containerize the application for reproducible deployment.

### CI/CD Pipeline

Automate testing and deployment with GitHub Actions.

### PDF Export

Generate documentation in PDF format.

### Multi-Provider Support

Support:

- OpenAI
- Gemini
- Anthropic
- OpenRouter

### Vector Database Integration

Add:

- FAISS
- ChromaDB

for semantic search and context retrieval.

---

## ⚠️ Disclaimer

This project is a research and portfolio prototype.

It is intended for experimentation and educational purposes and should not be considered production-ready software.

Generated outputs may contain inaccuracies or hallucinations. Human review is recommended before using the generated documentation in real-world environments.

---

## 👨‍💻 Author

**Shumit Roy**

Master's Student in AI Engineering of Autonomous Systems  
Technische Hochschule Ingolstadt (THI), Germany

Interests:

- Generative AI
- Computer Vision
- Autonomous Systems
- Machine Learning
- LangChain and Agentic AI

---

## 📜 License

This project is licensed under the **MIT License**.

You are free to:

- Use
- Modify
- Distribute
- Include in commercial or personal projects

provided that the original copyright notice and license are included.

See the [LICENSE](LICENSE) file for more details.
---

## ⭐ Acknowledgments

This project was built for learning, experimentation, and portfolio development in the field of Generative AI and Agentic AI systems.


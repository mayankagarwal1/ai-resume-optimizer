# AI Resume Optimizer using LangChain Chains

This project is part of my YouTube playlist:

**Study AI With Me: LangChain From Scratch**

In this project, we learn **LangChain Chains** by building a real-world application: an **AI Resume Optimizer**.

The application analyzes a resume using an LLM and provides intelligent suggestions to improve:

* Resume quality
* ATS compatibility
* Content clarity
* Overall presentation

---

## Project Objective

The goal of this project is to understand:

* LangChain Chains
* LCEL (LangChain Expression Language)
* Runnables
* Prompt + Model chaining
* Modular AI workflows

Instead of learning only theory, we learn by building.

---

## Features

* Resume text analysis
* Resume optimization suggestions
* ATS improvement recommendations
* Modular LangChain pipeline
* Streamlit user interface
* Groq LLM integration

---

## Tech Stack

* Python
* LangChain
* Groq
* Streamlit

---

## Project Structure

```bash
AI-Resume-Optimizer/
│── main.py
│── requirements.txt
│── chains.py
│── prompts.py
│── utils.py
│── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <your-repo-url>
cd AI-Resume-Optimizer
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Setup

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

---

## Run the Application

```bash
streamlit run main.py
```

Open browser:

```bash
http://localhost:8501
```

---

## Quick LangChain Setup

Chat Model using Groq:

```python
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama3-8b-8192",
    api_key="your_groq_api_key"
)

response = llm.invoke("What is LangChain?")
print(response.content)
```

Prompt Template:

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in simple words"
)

formatted_prompt = prompt.invoke(
    {"topic": "LangChain Chains"}
)

print(formatted_prompt)
```

---

## What You Will Learn

By building this project, you will understand:

* how chains work
* why giant prompts fail
* how LCEL improves readability
* how to compose reusable AI workflows

---

## YouTube Video

Watch full tutorial on YouTube:

The Oops Engineer
Study AI With Me: LangChain From Scratch

Add video link here.

---

## Connect With Me

LinkedIn:
[Mayank Agarwal Linkedin](https://www.linkedin.com/in/mayank-agarwal-829769191/)
YouTube:
[The OopsEngineer](https://www.youtube.com/@The.OopsEngineer)

---

## Future Improvements

* PDF resume upload
* Multiple resume formats
* Download optimized resume
* Multi-model support

---

## License

This project is open source and available under the MIT License.

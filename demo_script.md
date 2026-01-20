# 🎥 5-Minute Demo Script: AI Data Analyzer

Use this script to record your screen explanation.

## 0:00 - 0:45 | Introduction
**"Hi everyone! Today I'm demonstrating my AI Data Analyzer, a powerful local data usage tool built with Streamlit and Ollama."**
- **Problem Statement:** "Enterprises need to analyze sensitive data (like sales or PII) but often cannot send it to public cloud APIs due to compliance/privacy risks."
- **The Solution:** "I built a **Local-First Agent**. It runs entirely on your device using Ollama. This ensures 100% data privacy and zero cloud costs, while still delivering powerful RAG-like capabilities."
- **The Stack:** Built with **Streamlit** (frontend), **Python** (backend), and **Ollama** (for local AI models like Llama 3).

## 0:45 - 1:30 | Setup & Configuration
*(Show the Sidebar)*
- **Model Selection:** "One key feature I implemented is **Model Selection**. You can switch between powerful models like `mistral` or lightweight ones like `llama3.2:1b` directly from the UI to optimize for memory or speed."
- **Data Upload:** "It supports CSV and Excel files. I'll upload a sample sales dataset here."
*(Upload `sample_sales_data.csv`)*
- "Notice how it instantly detects the schema (columns, data types) without me doing anything."

## 1:30 - 3:00 | Live Demo (The "Wow" Moment)
*(Type a query in the chat)*
**Query:** "Show me a bar chart of Sales by Region"
- **Explain what's happening:** "Behind the scenes, the Agent is writing Python code using Pandas and Plotly to answer my question."
- **Show the result:** "And here is the interactive chart. It didn't just give text; it built a real visualization."

## 3:00 - 4:00 | Advanced Feature: Self-Healing Code
**"This is my favorite part. If the AI makes a mistake—like trying to use a column that doesn't exist—steps in to fix it."**
- **I built an **Auto-Correction System**. It catches errors, feeds them back to the LLM, and retries automatically until it gets the code right. You can even see the generated code here for full transparency."**
*(Expand "View Generated Code" to show the clean Python code)*

## 4:00 - 5:00 | Conclusion & Code Structure
*(Briefly switch to VS Code)*
- "The project is structured with a modular `AnalysisEngine` class to handle the AI logic and a clean `app.py` for the UI."
- "I also added a comprehensive README and git integration for version control."
**"Thanks for watching! This tool makes data analysis accessible, private, and resilient."**

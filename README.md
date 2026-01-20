# ⚡ AI Data Analyzer

A powerful local data analysis tool built with **Streamlit** and **Ollama**. Chat with your data, visualize trends, and get insights without sending your data to the cloud.

## 🚀 Features

- **Local Privacy**: Runs entirely on your machine using local LLMs (Mistral, Llama 3, etc.).
- **Auto-Schema**: Automatically detects column names and types.
- **Natural Language Queries**: Ask questions like "Plot sales by region" or "Show me the top 5 products".
- **Dynamic Visualizations**: Generates interactive Plotly charts.
- **Self-Healing Code**: Automatically fixes generated Python code if errors occur.
- **Model Selection**: Choose between models (e.g., `mistral` for power, `llama3.2:1b` for speed/low memory).

## 🏗️ Architecture & Design Decisions

### Why Local AI (Ollama) instead of Cloud APIs?
For this implementation, I chose a **Local-First Architecture** using **Ollama** instead of cloud providers (Azure/AWS) for specific reasons:
1.  **Data Privacy**: Financial/Sales data never leaves the user's machine, addressing a critical security requirement for enterprise data tools.
2.  **Zero-Latency Loop**: The "Self-Healing App" requires multiple rapid-fire roundtrips between the code runner and the LLM to fix errors. Local inference eliminates internet latency, making the "healing" process instant.
3.  **Cost Efficiency**: Eliminates token costs during the high-iteration development phase ("vibe coding"), allowing for unrestricted testing of the RAG/Agent workflows.
4.  **Agility**: Allowed for rapid prototyping of the **Agentic Workflow** (Code Generation -> Execution -> Correction) without managing cloud IAM roles or API quotas.

**Tech Stack:**
- **Frontend**: Streamlit
- **LLM Runtime**: Ollama (Mistral / Llama 3)
- **Engine**: Python (Pandas/Plotly)

## 🛠️ Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/<YOUR-USERNAME>/ai-data-analyzer.git
    cd ai-data-analyzer
    ```

2.  **Set up Python Environment**:
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Install Ollama**:
    Download and install [Ollama](https://ollama.com/).
    Pull the models you plan to use:
    ```bash
    ollama pull mistral
    ollama pull llama3.2:1b
    ```

## 🏃 Usage

**Easy Start (Windows):**
Double-click `run_app.bat`.

**Manual Start:**
```bash
streamlit run app.py
```

## 🧪 Testing

1.  Upload the included `sample_sales_data.csv`.
2.  Ask a question: *"Plot Profit vs Sales by Region"*
3.  Watch the magic happen! ✨

# ⚡ AI Data Analyzer

A powerful local data analysis tool built with **Streamlit** and **Ollama**. Chat with your data, visualize trends, and get insights without sending your data to the cloud.

## 🚀 Features

- **Local Privacy**: Runs entirely on your machine using local LLMs (Mistral, Llama 3, etc.).
- **Auto-Schema**: Automatically detects column names and types.
- **Natural Language Queries**: Ask questions like "Plot sales by region" or "Show me the top 5 products".
- **Dynamic Visualizations**: Generates interactive Plotly charts.
- **Self-Healing Code**: Automatically fixes generated Python code if errors occur.
- **Model Selection**: Choose between models (e.g., `mistral` for power, `llama3.2:1b` for speed/low memory).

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

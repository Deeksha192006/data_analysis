import streamlit as st
import pandas as pd
from analysis_engine import AnalysisEngine

# --- PAGE CONFIG ---
st.set_page_config(page_title="AI Data Analyzer", layout="wide")

# --- CUSTOM CSS FOR UI ENFORCEMENT ---
st.markdown("""
<style>
    /* Force Background Colors */
    .stApp { background-color: #0B0F14; }
    
    /* Card/Container Styling */
    div[data-testid="stExpander"], div[class*="stDataFrame"] {
        background-color: #111827;
        border: 1px solid #10B981;
        border-radius: 8px;
    }
    
    /* Text Colors */
    h1, h2, h3, p, div, label { color: #E5E7EB !important; }
    
    /* Accent Buttons */
    button[kind="primary"] {
        background-color: #10B981 !important;
        border: none;
        color: #0B0F14 !important;
    }
    
    /* Warning Text */
    .warning-text { color: #F59E0B !important; font-weight: bold; }
    
    /* Code block background */
    code { background-color: #111827 !important; color: #10B981 !important; }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR CONFIGURATION ---
with st.sidebar:
    st.header("Configuration")
    selected_model = st.selectbox(
        "Choose Model", 
        ["mistral", "llama3.2:1b", "llama3.2:3b", "qwen2.5:1.5b", "gemma:2b"],
        index=0
    )

# --- INITIALIZE ENGINE ---
if 'engine' not in st.session_state or st.session_state.engine.model != selected_model:
    st.session_state.engine = AnalysisEngine(model=selected_model)

# --- TITLE ---
st.title("⚡ AI Data Analyzer")
st.markdown("Upload CSV/Excel • Auto-Schema • Natural Language Queries")

# --- SIDEBAR: CONFIG & UPLOAD ---
with st.sidebar:
    st.header("Data Source")
    uploaded_file = st.file_uploader("Upload Data", type=['csv', 'xlsx'])
    
    if uploaded_file:
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            st.session_state.df = df
            st.success(f"Loaded: {len(df)} rows")
            
            # Profiling
            with st.expander("Data Schema", expanded=False):
                st.code(st.session_state.engine.analyze_schema(df))
                
        except Exception as e:
            st.markdown(f'<p class="warning-text">Error: {e}</p>', unsafe_allow_html=True)

# --- MAIN CHAT INTERFACE ---
if 'messages' not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "fig" in msg and msg["fig"]:
            st.plotly_chart(msg["fig"], use_container_width=True)
        if "code" in msg:
            with st.expander("View Generated Code"):
                st.code(msg["code"], language='python')

# Input Area
if prompt := st.chat_input("Ask a question about your data (e.g., 'Plot sales by category')..."):
    if 'df' not in st.session_state:
        st.warning("Please upload a dataset first.")
    else:
        # 1. User Message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # 2. Assistant Logic
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            message_placeholder.markdown("Generating logic...")
            
            try:
                # Step A: Generate Code
                code = st.session_state.engine.generate_code(st.session_state.df, prompt)
                
                # Step B: Execute Code
                exec_result = st.session_state.engine.execute_code(st.session_state.df, code)
                
                # Auto-Correction Retry
                if not exec_result["success"]:
                    with st.spinner("🤖 Self-Correcting Error..."):
                        fixed_code = st.session_state.engine.fix_code(st.session_state.df, exec_result["code"], exec_result["error"])
                        exec_result = st.session_state.engine.execute_code(st.session_state.df, fixed_code)
                
                if exec_result["success"]:
                    # Step C: Explanation
                    result_preview = str(exec_result["result"]) if exec_result["result"] is not None else "Chart generated."
                    explanation = st.session_state.engine.explain_result(prompt, result_preview)
                    
                    # Final Response Construction
                    final_response = f"{explanation}\n\n"
                    if exec_result["result"] is not None and not isinstance(exec_result["result"], pd.DataFrame):
                        final_response += f"**Result:** {exec_result['result']}"
                    
                    message_placeholder.markdown(final_response)
                    
                    # Render Dataframes/Charts immediately
                    if isinstance(exec_result["result"], pd.DataFrame):
                        st.dataframe(exec_result["result"])
                    if exec_result["fig"]:
                        st.plotly_chart(exec_result["fig"], use_container_width=True)
                        
                    # Save to history
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": final_response,
                        "code": exec_result["code"],
                        "fig": exec_result["fig"]
                    })
                    
                else:
                    error_msg = f"❌ Execution Error: {exec_result['error']}"
                    message_placeholder.markdown(f'<p class="warning-text">{error_msg}</p>', unsafe_allow_html=True)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})
                    # Show code causing error for debugging
                    with st.expander("View Code (Error Debug)"):
                        st.code(exec_result["code"], language='python')

            except Exception as e:
                st.error(f"Pipeline Error: {e}")
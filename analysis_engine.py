import pandas as pd
import ollama
import re
import plotly.express as px
import plotly.graph_objects as go

class AnalysisEngine:
    def __init__(self, model="mistral"):
        self.model = model

    def analyze_schema(self, df):
        """Returns column names and data types as a string."""
        buffer = []
        for col, dtype in df.dtypes.items():
            buffer.append(f"- {col} ({dtype})")
        return "\n".join(buffer)

    def generate_code(self, df, query):
        """
        Asks LLM to generate Pandas code based on the query and schema.
        LLM NEVER calculates numbers, only writes code.
        """
        schema = self.analyze_schema(df)
        
        prompt = f"""
        You are a Python Data Analyst. 
        Given a pandas DataFrame named `df` with the following schema:
        {schema}
        
        Write Python code to answer this query: "{query}"
        
        RULES:
        1. Use Pandas/NumPy for ALL calculations. Do not calculate manually.
        2. If the user asks for a visualization, use Plotly Express (`px`) and save the figure to a variable named `fig`.
        3. If the user asks for a calculation (table/number), save the result to a variable named `result`.
        4. Wrap the code in ```python``` blocks.
        5. Do not show the dataframe unless asked (use .head() if printing).
        6. IMPORT NOTHING. Assume `pd`, `px`, `np` are already imported.
        7. CRITICAL: DO NOT CREATE A NEW DATAFRAME. Use the `df` variable that is passed to you. It is already loaded.
        8. CRITICAL: DO NOT WRITE `df = ...`.
        9. DO NOT save the plot (no `savefig`, no `write_html`). Just assign it to `fig`.
        10. DO NOT use Matplotlib. Use ONLY Plotly Express.
        11. WRITE ONLY CODE. NO EXPLANATION. NO COMMENTS needed.
        
        Example Response:
        ```python
        # Calculate sales
        result = df.groupby('Category')['Sales'].sum()
        # Plot
        fig = px.bar(result, x='Category', y='Sales')
        ```
        """
        
        response = ollama.chat(model=self.model, messages=[
            {'role': 'user', 'content': prompt}
        ])
        
        return response['message']['content']

    def execute_code(self, df, code_snippet):
        """
        Safely executes the generated code on the provided dataframe.
        """
        # Clean the code (remove markdown tags)
        # Regex to capture content inside ```python ... ``` or just ``` ... ```
        match = re.search(r'```(?:python)?\s*(.*?)```', code_snippet, re.DOTALL)
        if match:
            code_clean = match.group(1).strip()
        else:
            # Fallback: if no backticks, assume the whole response is code (risky but needed for some models)
            # But try to strip common chat prefixes if possible, or just exact match
            code_clean = re.sub(r'```python|```', '', code_snippet).strip()
        
        # execution context
        local_vars = {
            "df": df,
            "pd": pd,
            "px": px,
            "go": go,
            "result": None,
            "fig": None
        }
        
        try:
            # Pass local_vars as GLOBALS so functions defined in code can access top-level imports/vars
            exec(code_clean, local_vars)
            
            # Smart Figure Detection: If 'fig' isn't there, look for ANY Plotly figure
            if local_vars.get("fig") is None:
                for var_name, var_val in local_vars.items():
                    if var_name not in ["df", "pd", "px", "go", "result"] and hasattr(var_val, "show") and "plotly" in str(type(var_val)):
                        local_vars["fig"] = var_val
                        break
            
            return {
                "success": True, 
                "result": local_vars.get("result"), 
                "fig": local_vars.get("fig"),
                "code": code_clean
            }
        except Exception as e:
            return {"success": False, "error": str(e), "code": code_clean}

    def fix_code(self, df, broken_code, error_message):
        """
        Asks LLM to fix the broken code based on the error message.
        """
        schema = self.analyze_schema(df)
        prompt = f"""
        You are a Python Data Analyst fixing your own code.
        Schema: {schema}
        
        The following code failed:
        ```python
        {broken_code}
        ```
        
        Error: {error_message}
        
        Task: Fix the code to resolve the error.
        
        RULES:
        1. Fix ONLY the cited error.
        2. Verify column names match the dataframe or your aggregations.
        3. Use `df` variable provided. DO NOT create new sample data.
        4. Return ONLY the fixed Python code in ```python``` blocks.
        5. IMPORT NOTHING. Assume `pd`, `px`, `np` are already imported.
        """
         
        response = ollama.chat(model=self.model, messages=[
            {'role': 'user', 'content': prompt}
        ])
        
        return response['message']['content']

    def explain_result(self, query, result_summary):
        """
        Generates a Natural Language explanation of the result.
        """
        prompt = f"""
        The user asked: "{query}"
        The data analysis returned: {result_summary}
        
        Briefly explain these findings in natural language. Focus on insights.
        """
        response = ollama.chat(model=self.model, messages=[
            {'role': 'user', 'content': prompt}
        ])
        return response['message']['content']
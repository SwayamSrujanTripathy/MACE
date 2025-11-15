import streamlit as st
import pandas as pd
from src.agents.supervisor import process_intervention
# Mocking extraction for now (until LlamaParse integration)
import json

st.set_page_config(page_title="MACE: Cost Estimator", layout="wide")

st.title("🚧 MACE: Material Audit Cost Engine")
st.markdown("### Agentic AI for Road Safety Cost Estimation")

uploaded_file = st.file_uploader("Upload Intervention Report (PDF)", type=["pdf"])

if uploaded_file:
    with st.spinner("👀 Vision Agent scanning document..."):
        # Simulation of Extraction Step
        # In real app: extracted_data = call_llama_parse(uploaded_file)
        extracted_interventions = [
            {"name": "Speed Hump", "material": "Bitumen", "length": 7.0, "width": 3.5},
            {"name": "Warning Sign", "material": "Retro-Reflective Sheeting", "length": 0.6, "width": 0.6},
            {"name": "Lane Marking", "material": "Thermoplastic Paint", "length": 100, "width": 0.1}
        ]
        st.success(f"Extracted {len(extracted_interventions)} interventions.")

    if st.button("💰 Generate Cost Estimate"):
        results = []
        progress_bar = st.progress(0)
        
        for i, task in enumerate(extracted_interventions):
            with st.status(f"Processing: {task['name']}..."):
                # Call the Supervisor
                res = process_intervention(task)
                results.append(res)
                st.write(f"✅ Cost: ₹{res['total_cost']}")
            progress_bar.progress((i + 1) / len(extracted_interventions))

        # Display Final DataFrame
        st.divider()
        st.subheader("📋 Material Cost Sheet")
        df = pd.DataFrame(results)
        st.dataframe(df, use_container_width=True)
        
        total_project_cost = df['total_cost'].sum()
        st.metric(label="Total Material Estimate", value=f"₹ {total_project_cost:,.2f}")
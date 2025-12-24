import streamlit as st
import PyPDF2
import sys
import os
import re
import psutil
from orchestrator import EcolensOrchestrator

# --- PAGE CONFIG ---
st.set_page_config(page_title="Ecolens AI Auditor", page_icon="🌿", layout="wide")

# --- CUSTOM CSS FIX ---
st.markdown(
    """
    <style>
    .main { background-color: #f8f9fa; }

    /* Metric Container Fix */
    .stMetric {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        min-width: 200px;
    }

    /* Fix metric label + value color */
    .stMetric label, .stMetric div {
        color: #1b5e20 !important;
    }

    .stMetric div[data-testid="stMetricValue"] {
        font-size: 32px !important;
        font-weight: 700 !important;
        color: #1b5e20 !important;
    }

    .stAlert { border-radius: 10px; }
    h1, h2, h3 { color: #1b5e20; }
    </style>
    """,
    unsafe_allow_html=True
)

# --- PDF PROCESSING ENGINE ---
def extract_text_from_pdf(file):
    try:
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        max_pages = min(len(pdf_reader.pages), 8)  
        for i in range(max_pages):
            page = pdf_reader.pages[i]
            content = page.extract_text()
            if content:
                text += content + "\n"
        cleaned_text = re.sub(r'[^\x00-\x7F]+', ' ', text)
        return cleaned_text
    except Exception as e:
        st.error(f"Error parsing PDF: {e}")
        return None

# --- SIDEBAR ---
with st.sidebar:
    st.title("🌿 Ecolens AI")
    st.write("Professional ESG Auditing")
    st.divider()
    
    company_name = st.text_input("Company Name", "Amazon")
    industry = st.selectbox("Sector", ["technology", "manufacturing", "retail", "energy", "logistics"])
    

# --- MAIN UI ---
st.title("Sustainability Report Auditor")
st.markdown("##### Upload a PDF report to verify environmental claims and generate an action plan.")

uploaded_file = st.file_uploader("Upload PDF Report", type="pdf", label_visibility="collapsed")

if uploaded_file:
    st.success(f"📄 '{uploaded_file.name}' ready for audit.")
    
    if st.button("🚀 Run Full AI Audit", type="primary", use_container_width=True):
        with st.spinner("Reading PDF and extracting metrics..."):
            raw_text = extract_text_from_pdf(uploaded_file)
            
        if raw_text:
            try:
                with st.spinner("AI is auditing claims ..."):
                    engine = EcolensOrchestrator()
                    report = engine.run_full_audit(company_name, industry, raw_text)
                
                st.divider()
                
                col1, col2 = st.columns([1, 2.5], gap="large")
                
                with col1:
                    st.header("🔍 Verification")
                    st.metric("Green washing Risk Level", report['risk'])
                    
                    st.write("#### Identified Metrics")
                    if report['impact']:
                        for impact in report['impact']:
                            st.info(impact)
                    else:
                        st.warning("No hard metrics detected in scanned pages.")
                    
                    conf_score = 90 if report['risk'] == "NONE" else 40
                    st.write(f"**Transparency Score:** {conf_score}%")
                    st.progress(conf_score / 100)

                with col2:
                    st.header("💡 Strategic Roadmap")
                    st.markdown(report['strategy'])
                    
                    st.download_button(
                        label="📥 Download Audit Summary (.md)",
                        data=report['strategy'],
                        file_name=f"Ecolens_{company_name}_Audit.md",
                        mime="text/markdown"
                    )
            except Exception as e:
                st.error(f"Analysis Error: {e}")
                st.info("Check if your model files are located in the /models/ folder.")
else:
    st.write("---")
    st.write("Please upload a PDF file in the box above to begin the audit process.")

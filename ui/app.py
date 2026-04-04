import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from orchestrator.crew import FinancialCrew

crew = FinancialCrew()

st.title("AI Financial Analysis Agent Crew")

company = st.text_input("Company Name")

ticker = st.text_input("Ticker")

start = st.date_input("Start Date")

end = st.date_input("End Date")

if st.button("Generate Report"):

    result = crew.run(company, ticker, str(start), str(end))

    st.subheader("Stock Chart")

    st.plotly_chart(result["chart"])

    st.subheader("AI Report")

    st.write(result["report"])

    with open(result["pdf"], "rb") as f:

        st.download_button("Download PDF", f, file_name=result["pdf"])
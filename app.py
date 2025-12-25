import streamlit as st 
import requests 

BACKEND_URL = "http://localhost:8000"
st.set_page_config(page_title="Stock Picker AI", layout="wide") 
st.title("AI Stock Picker") 
st.write("Enter a sector to find trending companies and the best investment opportunity.")


sector = st.text_input(
    "Enter sector (e.g., Technology, Healthcare, Finance)",
    placeholder = "Technology" 
)

run_button = st.button("🚀 Run Stock Picker") 

if run_button:
    if not sector.strip():
        st.warning("Please enter a sector.") 
    else:
        with st.spinner("Running the Agent..... this may take a while ⏳"):
            response = requests.post(
                f"{BACKEND_URL}/run",
                json={"sector":sector} 
            )

        if response.status_code != 200:
            st.error("Failed to run the agent.") 
        else:
            data = response.json() 

            if data["status"] != "success":
                st.error(data.get("message", "Unknown error"))
            else:
                st.success("Report generated successfully") 
                st.subheader("Investment Decision Report") 
                st.markdown(data["report_content"]) 

                st.download_button(
                    label="⬇️Download Report",
                    data=data["report_content"],
                    file_name="report.md",
                    mime="text/markdown"
                )


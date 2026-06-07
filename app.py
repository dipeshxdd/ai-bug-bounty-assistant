import streamlit as st
from analyzer import analyze_request

st.set_page_config(page_title="AI Bug Bounty Assistant", page_icon="🛡️", layout="wide")
st.title("🛡️ AI Bug Bounty Assistant")
st.caption("Powered by Mistral (local) — No API key needed")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥 Input")
    request_input = st.text_area(
        "Paste Raw HTTP Request (Burp Suite / cURL)",
        height=350,
        placeholder="GET /api/user/profile?id=123 HTTP/1.1\nHost: example.com"
    )
    analyze_btn = st.button("🔍 Analyze Request", type="primary", use_container_width=True)

with col2:
    st.subheader("📄 Security Report")
    if analyze_btn:
        if not request_input.strip():
            st.warning("Please paste an HTTP request first.")
        else:
            with st.spinner("Analyzing... (30-60 seconds)"):
                result = analyze_request(request_input)
            st.markdown(result)
            st.download_button("💾 Download Report", data=result,
                file_name="report.md", mime="text/markdown", use_container_width=True)
    else:
        st.info("Your report will appear here after analysis.")

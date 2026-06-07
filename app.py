import streamlit as st
from analyzer import analyze_request

st.set_page_config(page_title="AI Bug Bounty Assistant", page_icon="🛡️", layout="wide")

st.markdown("""
<style>
    .stTextArea textarea { font-family: monospace; font-size: 13px; }
    .stButton button { background-color: #ff4b4b; color: white; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

st.title("🛡️ AI Bug Bounty Assistant")
st.caption("Powered by Mistral (local) — No API key needed | Built for HackerOne researchers")
st.divider()

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥 HTTP Request Input")
    vuln_type = st.selectbox("Hint: Vulnerability Type (optional)", [
        "Auto Detect", "IDOR", "SSRF", "XSS",
        "SQL Injection", "Auth Bypass", "GraphQL Issue", "File Upload", "CSRF"
    ])
    request_input = st.text_area(
        "Paste Raw HTTP Request (Burp Suite / cURL)",
        height=320,
        placeholder="POST /api/v1/user/update HTTP/1.1\nHost: target.com\nAuthorization: Bearer eyJ...\n\n{\"user_id\": \"456\"}"
    )
    analyze_btn = st.button("🔍 Analyze Request", type="primary", use_container_width=True)

with col2:
    st.subheader("📄 Security Report")
    if analyze_btn:
        if not request_input.strip():
            st.warning("Please paste an HTTP request first.")
        else:
            hint = f"\n\nFocus on {vuln_type} vulnerabilities." if vuln_type != "Auto Detect" else ""
            with st.spinner("Analyzing with Mistral AI... (30-60 seconds)"):
                result = analyze_request(request_input + hint)
            st.success("Analysis complete!")
            st.markdown(result)
            st.divider()
            st.download_button(
                "💾 Download Report (.md)",
                data=result,
                file_name="hackerone_report.md",
                mime="text/markdown",
                use_container_width=True
            )
    else:
        st.info("Paste a request and click Analyze to get your report.")
        st.markdown("""
        **Supported vulnerability types:**
        - IDOR / Broken Access Control
        - SSRF / CSRF
        - XSS (Reflected, Stored, DOM)
        - SQL / NoSQL Injection
        - Auth Bypass / JWT issues
        - GraphQL vulnerabilities
        - File Upload exploits
        """)

def build_prompt(request_text):
    return f"""You are a senior bug bounty hunter and security researcher.

Analyze the following HTTP request for security vulnerabilities.

## Vulnerability Analysis
- Identified vulnerabilities (IDOR, SSRF, XSS, SQLi, Auth Bypass, GraphQL, File Upload)
- Severity: Low / Medium / High / Critical

## HackerOne Report
**Title:**
**Summary:**
**Steps to Reproduce:**
**Impact:**
**Exploitation Scenario:**
**Remediation:**

## Next Testing Ideas
- Suggested payloads and attack vectors

HTTP REQUEST:
{request_text}
"""

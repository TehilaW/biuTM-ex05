import ast
import os
import sys

# Prevent Python 3.14 import crash for google.protobuf
sys.modules['google._upb._message'] = None
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"

# Disable OpenTelemetry and CrewAI telemetry to prevent network hangs in firewalled sandbox
os.environ["OTEL_SDK_DISABLED"] = "true"
os.environ["CREWAI_TELEMETRY_OPT_OUT"] = "true"

# Python 3.14 compatibility patch for docstring-parser / instructor
if not hasattr(ast, "NameConstant"):
    ast.NameConstant = ast.Constant
if not hasattr(ast, "Num"):
    ast.Num = ast.Constant
if not hasattr(ast, "Str"):
    ast.Str = ast.Constant
if not hasattr(ast, "Bytes"):
    ast.Bytes = ast.Constant


import requests
# Monkey patch requests to increase timeout for Gemini API REST requests
original_request = requests.Session.request
def patched_request(self, method, url, *args, **kwargs):
    if "generativelanguage" in url:
        if "timeout" in kwargs and kwargs["timeout"] is not None:
            kwargs["timeout"] = max(kwargs["timeout"], 300.0)
        else:
            kwargs["timeout"] = 300.0
    return original_request(self, method, url, *args, **kwargs)
requests.Session.request = patched_request

# Monkey patch google.api_core.exceptions.format_http_response_error to fix list payload parsing bug
import google.api_core.exceptions as g_exceptions
original_format_http_response_error = g_exceptions.format_http_response_error
def patched_format_http_response_error(response, method, url, payload):
    if isinstance(payload, list):
        if len(payload) > 0:
            payload = payload[0]
        else:
            payload = {}
    return original_format_http_response_error(response, method, url, payload)
g_exceptions.format_http_response_error = patched_format_http_response_error



import streamlit as st
import time
import threading
from dotenv import load_dotenv



# Add src to sys.path to resolve main
sys.path.append(os.path.dirname(__file__))
from main import run_financial_crew

# Load environment variables
load_dotenv()

# Basic config
st.set_page_config(page_title="AI Financial Agent Crew", page_icon="📈", layout="wide")

# 1. Language and I18n translations
lang = st.sidebar.selectbox("🌐 Select Language / בחר שפה", ["עברית", "English"])

translations = {
    "עברית": {
        "title": "📈 צוות סוכני AI לניתוח פיננסי ואבטחת מידע",
        "subtitle": "מערכת מבוססת CrewAI המשלבת סוכן אבטחה, אנליסט, אסטרטג ועורך - פרויקט מצטיין BIU",
        "sidebar_hdr": "⚙️ קונפיגורציה",
        "api_label": "מפתח Gemini API (נטען אוטומטית):",
        "serper_label": "מפתח Serper Google Search (בונוס):",
        "manual_tab": "🔎 ניתוח ידני",
        "gmail_tab": "📧 סריקת Gmail אוטומטית",
        "input_label": "הזן שאילתה לניתוח (למשל: 'AAPL' או 'ניתוח מניית TSLA'):",
        "btn_analyze": "הפעל צוות סוכנים 🚀",
        "btn_gmail_scan": "הפעל סריקת תיבת מייל 📥",
        "live_logs": "📋 לוח פעילות ולוגים בזמן אמת (Live Logs):",
        "no_logs": "ממתין לפעילות...",
        "result_hdr": "📝 דוח סוכנים סופי (Bilingual Report):",
        "security_warning": "🚨 סוכן האבטחה זיהה סכנה! הפנייה סווגה כחשודה.",
        "success_msg": "הסריקה והניתוח הסתיימו בהצלחה!",
        "polling_info": "💡 סוכן ה-Gmail יסרוק הודעות שלא נקראו מהימים האחרונים וישיב אוטומטית עם דוח מפורט.",
    },
    "English": {
        "title": "📈 AI Financial Agent Crew & Cyber Security",
        "subtitle": "Multi-agent CrewAI system with Sanitizer, Analyst, Strategist & Editor personas - BIU Excellence",
        "sidebar_hdr": "⚙️ Configuration",
        "api_label": "Gemini API Key (auto-loaded):",
        "serper_label": "Serper Google Search Key (Bonus):",
        "manual_tab": "🔎 Manual Analysis",
        "gmail_tab": "📧 Automated Gmail Scan",
        "input_label": "Enter asset to analyze (e.g. 'AAPL' or 'Nvidia stock analysis'):",
        "btn_analyze": "Execute CrewAI Agents 🚀",
        "btn_gmail_scan": "Scan Gmail Inbox 📥",
        "live_logs": "📋 Real-Time Activity & Logic Logs:",
        "no_logs": "Waiting for activity...",
        "result_hdr": "📝 Final Agent Report (Bilingual Report):",
        "security_warning": "🚨 Security agent blocked the request due to injection risk!",
        "success_msg": "Scan and analysis completed successfully!",
        "polling_info": "💡 Gmail agent will scan unprocessed messages and reply with the final report automatically.",
    }
}

t = translations[lang]

# 2. Inject custom CSS for LTR/RTL support and premium dark-mode styling
if lang == "עברית":
    st.markdown("""
    <style>
    h1, h2, h3, p, label, .stMarkdown, div[data-testid="stMarkdownContainer"] p { direction: RTL !important; text-align: right !important; }
    .stTextInput input { text-align: left !important; direction: LTR !important; }
    pre { direction: LTR !important; text-align: left !important; }
    </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("<style>h1, h2, h3, p, label, .stMarkdown { direction: LTR !important; text-align: left !important; }</style>", unsafe_allow_html=True)

# Layout
st.title(t["title"])
st.caption(t["subtitle"])
st.markdown("---")

# Sidebar settings
st.sidebar.subheader(t["sidebar_hdr"])
gemini_key = st.sidebar.text_input(t["api_label"], type="password", value=os.getenv("GEMINI_API_KEY", ""))
serper_key = st.sidebar.text_input(t["serper_label"], type="password", value=os.getenv("SERPER_API_KEY", ""))

if gemini_key:
    os.environ["GEMINI_API_KEY"] = gemini_key
if serper_key:
    os.environ["SERPER_API_KEY"] = serper_key

# 3. Main Operational Tabs
tab1, tab2 = st.tabs([t["manual_tab"], t["gmail_tab"]])

# Real-time log tracking file
RUNTIME_LOG_FILE = "agent_runtime.log"

def clear_logs():
    with open(RUNTIME_LOG_FILE, "w", encoding="utf-8") as f:
        f.write("")

def get_logs():
    if os.path.exists(RUNTIME_LOG_FILE):
        with open(RUNTIME_LOG_FILE, "r", encoding="utf-8") as f:
            return f.read()
    return ""

# Tab 1: Manual Analysis
with tab1:
    user_query = st.text_input(t["input_label"], value="AAPL")
    
    col_run, _ = st.columns([1, 4])
    
    with col_run:
        run_btn = st.button(t["btn_analyze"], type="primary", use_container_width=True)
        
    if run_btn:
        if not gemini_key:
            st.error("Error: Gemini API Key is required!")
        else:
            clear_logs()
            log_container = st.empty()
            
            # Start CrewAI execution in a thread
            result_box = st.empty()
            
            # Use a thread-safe local dictionary for storing the result
            thread_result = {}
            
            def run_and_display():
                try:
                    res = run_financial_crew(user_query)
                    thread_result["manual_result"] = res
                except Exception as e:
                    thread_result["manual_result"] = f"Error during execution: {e}"
            
            t_run = threading.Thread(target=run_and_display)
            t_run.start()
            
            # Stream logs to UI
            while t_run.is_alive():
                logs = get_logs()
                log_container.code(logs if logs else t["no_logs"], language="text")
                time.sleep(0.5)
                
            # Final updates
            logs = get_logs()
            log_container.code(logs, language="text")
            
            # Read from dict in main thread (safe) and save to session state
            final_report = thread_result.get("manual_result", "")
            st.session_state["manual_result"] = final_report
            st.success(t["success_msg"])
            
            st.markdown(f"### {t['result_hdr']}")
            st.markdown(final_report)

# Tab 2: Gmail Scanning
with tab2:
    st.info(t["polling_info"])
    gmail_btn = st.button(t["btn_gmail_scan"], type="secondary", use_container_width=True)
    
    if gmail_btn:
        if not gemini_key:
            st.error("Error: Gemini API Key is required!")
        else:
            clear_logs()
            log_container = st.empty()
            
            # Gmail pipeline running thread
            def run_gmail_pipeline():
                try:
                    from gmail_client import GmailClient
                    import main
                    
                    main.log_runtime("📡 Initializing Gmail API connection...")
                    client = GmailClient()
                    emails = client.fetch_unprocessed_emails()
                    
                    main.log_runtime(f"📥 Found {len(emails)} unprocessed emails requesting financial analysis.")
                    
                    for idx, email in enumerate(emails, 1):
                        main.log_runtime(f"\n📧 Processing email {idx}/{len(emails)} from {email['sender']}")
                        main.log_runtime(f"Subject: {email['subject']}")
                        main.log_runtime(f"Content: {email['body']}")
                        
                        # Execute CrewAI on email body
                        report = run_financial_crew(email['body'])
                        
                        # Reply back with the report
                        main.log_runtime(f"📤 Replying to {email['sender']} with structured report...")
                        client.send_reply(email['sender'], email['threadId'], email['subject'], report)
                        
                        # Mark as processed
                        client.mark_as_processed(email['id'], email['label_id_to_add'])
                        
                        # Wait 30 seconds between emails to save tokens
                        if idx < len(emails):
                            main.log_runtime("⏳ Waiting 30 seconds before next email request...")
                            time.sleep(30)
                            
                    main.log_runtime("\n🏁 Gmail inbox processing complete.")
                except Exception as e:
                    import main
                    main.log_runtime(f"❌ Error in Gmail execution loop: {e}")
            
            t_gmail = threading.Thread(target=run_gmail_pipeline)
            t_gmail.start()
            
            while t_gmail.is_alive():
                logs = get_logs()
                log_container.code(logs if logs else t["no_logs"], language="text")
                time.sleep(0.5)
                
            logs = get_logs()
            log_container.code(logs, language="text")
            st.success(t["success_msg"])

# Sidebar Cost Monitoring
st.sidebar.markdown("---")
st.sidebar.subheader("💰 Real-time Cost & Token Tracker")
logs_content = get_logs()
# Try parsing total token counts and execution costs from logs
total_t = 0
cost_est = 0.0

# Scan all logs for cost lines
import re
cost_matches = re.findall(r'Cost: \$([0-9]+(?:\.[0-9]+)?)', logs_content)
if cost_matches:
    cost_est = sum(float(c) for c in cost_matches)

st.sidebar.metric(label="Total cost in USD (Estimated)", value=f"${cost_est:.6f}")

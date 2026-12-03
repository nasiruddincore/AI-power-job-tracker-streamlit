# Job Application Tracker Portal (Streamlit)

A Streamlit application to manage job applications across stages (`SAVED`, `APPLIED`, `OA`, `SCREEN`, `TECH`, `HM`, `OFFER`, `ACCEPTED`, `REJECT`, `WITHDRAWN`), track follow-up tasks with `.ics` calendar exports, import roles via CSV or pasted job descriptions, score resume keyword alignment, and inspect funnel analytics.

## Quick Start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app/main.py
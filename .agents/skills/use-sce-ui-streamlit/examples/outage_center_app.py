"""
SCE Outage Center — runnable Streamlit example.
============================================================================
A worked example of building an SCE-conformant page with the bundled theme.
It is ONE way to assemble the parts, not a required layout — recompose freely
for the app you're actually building (see SKILL.md, "What's fixed vs. yours").

Run it:
    pip install streamlit
    # copy assets/sce_theme.py next to this file (or keep them together)
    # copy assets/config.toml -> .streamlit/config.toml
    streamlit run outage_center_app.py

Notice: there is not one raw #hex, off-grid px, or non-brand font in this file.
Every color/space/type value comes from a token (Python constant, CSS variable,
or a component helper). Run the conformance checker to prove it:
    python3 ../scripts/check_sce_conformance.py outage_center_app.py
"""

import streamlit as st

from sce_theme import (
    inject_sce_theme,
    sce_header,
    sce_hero,
    sce_metric_row,
    sce_badge,
    sce_callout,
    sce_footer,
)

st.set_page_config(page_title="SCE Outage Center", page_icon="⚡", layout="wide")

# 1) Inject the design system ONCE, before anything renders.
inject_sce_theme()  # external-facing app → keep the default brand-yellow accent

# 2) Header — primary brand logo (inlined from assets/brand/), public nav.
sce_header(
    "Outage Center",
    logo="primary",  # inline the bundled SCE logo; use "light" on dark backgrounds
    nav=[
        ("Home", "#"),
        ("Outages", "#", True),  # active
        ("Report", "#"),
        ("Help", "#"),
    ],
)

# 3) Hero.
sce_hero(
    "Outage Center",
    "Real-time outage status and reporting across your service area.",
)

# 4) Metric cards with SCE icons (native st.metric also adopts the card look).
sce_metric_row([
    {"label": "Active Outages", "value": "6", "sub": "Across your service area", "icon": "bolt"},
    {"label": "Customers Affected", "value": "1,204", "sub": "Updated 5 min ago", "icon": "users"},
    {"label": "Crews Dispatched", "value": "9", "sub": "On the way", "icon": "map-pin"},
    {"label": "Avg. Restore Time", "value": "2.4h", "sub": "Last 24 hours", "icon": "clock"},
])

st.write("")  # spacer

# 5) Two-column: report form + status sidebar.
main, side = st.columns([2, 1])

with main:
    st.subheader("Report an Outage")
    st.caption("Tell us where you've lost power so we can dispatch a crew.")
    with st.form("report"):
        c1, c2 = st.columns(2)
        with c1:
            st.text_input("Service address", placeholder="123 Main St")
        with c2:
            st.text_input("ZIP code", placeholder="91101")
        st.selectbox("What are you experiencing?",
                     ["Complete power loss", "Partial power", "Flickering lights", "Downed line"])
        st.text_area("Additional details (optional)", placeholder="Describe what you're seeing…")
        st.form_submit_button("Submit report")  # styled as the SCE primary button

with side:
    st.subheader("Your Area")
    st.markdown(
        f"Status: {sce_badge('Restoring', 'warning')}",
        unsafe_allow_html=True,
    )
    sce_callout(
        "Estimated restoration",
        "Crews expect power back by 4:30 PM. We'll text you when it's restored.",
        kind="info",
    )
    sce_callout(
        "Safety first",
        "Stay at least 30 feet away from any downed power line and call 911.",
        kind="warning",
    )

sce_footer()

"""
SCE Energy Dashboard — interactive Streamlit sample app.
=========================================================
Demonstrates: st.tabs, st.sidebar filters, st.session_state, charts,
forms, sliders, selectboxes, and metric cards — all styled with the
SCE Design System 1.7 theme.

Run:
    pip install streamlit
    streamlit run app.py
"""

import random
import streamlit as st

from sce_theme import (
    inject_sce_theme,
    sce_header,
    sce_hero,
    sce_metric_row,
    sce_badge,
    sce_callout,
    sce_footer,
    BRAND,
    SPACING,
)

# ---------------------------------------------------------------------------
# Page config — must be first Streamlit call
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="SCE Energy Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inject the full SCE design system
inject_sce_theme()

# ---------------------------------------------------------------------------
# Synthetic data helpers (no external dependencies)
# ---------------------------------------------------------------------------
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

ZONES = ["Los Angeles Basin", "Inland Empire", "Orange County",
         "San Gabriel Valley", "South Bay", "Coachella Valley"]

RATE_PLANS = {
    "Time-of-Use Peak (TOU-D-PRIME)": {"baseline": 0.29, "off_peak": 0.18, "peak": 0.54},
    "Tiered Rate (TIERED)":           {"baseline": 0.22, "off_peak": 0.22, "peak": 0.36},
    "EV TOU (TOU-D-EVRAT)":           {"baseline": 0.21, "off_peak": 0.15, "peak": 0.51},
    "Net Energy Metering (NEM 3.0)":  {"baseline": 0.19, "off_peak": 0.13, "peak": 0.48},
}

APPLIANCES = {
    "Central A/C (3-ton)":  3500,
    "Electric Water Heater": 4000,
    "Electric Dryer":        5000,
    "Refrigerator":           150,
    "Dishwasher":             1800,
    "EV Charger (Level 2)":  7200,
    "LED Lighting (whole home)": 200,
    "Pool Pump":             1100,
}


def _seed_usage(zone: str, months: int) -> list[float]:
    """Return deterministic-ish monthly kWh values for the selected zone."""
    random.seed(hash(zone) % 9999)
    summer = [420, 390, 360, 340, 500, 680, 820, 800, 660, 480, 380, 400]
    return [max(100.0, summer[i % 12] + random.uniform(-30, 30)) for i in range(months)]


def _seed_cost(usage: list[float], plan: str) -> list[float]:
    rates = RATE_PLANS[plan]
    blended = (rates["baseline"] + rates["off_peak"] + rates["peak"]) / 3
    return [round(u * blended, 2) for u in usage]


# ---------------------------------------------------------------------------
# Session state defaults
# ---------------------------------------------------------------------------
if "zone" not in st.session_state:
    st.session_state.zone = ZONES[0]
if "plan" not in st.session_state:
    st.session_state.plan = list(RATE_PLANS.keys())[0]
if "months_back" not in st.session_state:
    st.session_state.months_back = 12
if "alert_dismissed" not in st.session_state:
    st.session_state.alert_dismissed = False
if "calc_result" not in st.session_state:
    st.session_state.calc_result = None

# ---------------------------------------------------------------------------
# Sidebar — global filters
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        "<div style='padding:var(--sce-spacing-4) 0'>"
        "<span style='font-size:var(--sce-font-size-sm);color:var(--sce-text-secondary)'>"
        "FILTERS</span></div>",
        unsafe_allow_html=True,
    )

    st.session_state.zone = st.selectbox(
        "Service territory",
        ZONES,
        index=ZONES.index(st.session_state.zone),
    )

    st.session_state.plan = st.selectbox(
        "Rate plan",
        list(RATE_PLANS.keys()),
        index=list(RATE_PLANS.keys()).index(st.session_state.plan),
    )

    st.session_state.months_back = st.slider(
        "History (months)",
        min_value=3,
        max_value=24,
        value=st.session_state.months_back,
        step=1,
    )

    st.divider()
    st.caption("SCE Energy Dashboard v1.0")

# ---------------------------------------------------------------------------
# Pull filter values from session state
# ---------------------------------------------------------------------------
zone: str = st.session_state.zone
plan: str = st.session_state.plan
n: int = st.session_state.months_back

usage_data = _seed_usage(zone, n)
cost_data = _seed_cost(usage_data, plan)
label_data = [MONTHS[i % 12] for i in range(n)]

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
sce_header(
    "Energy Dashboard",
    logo="primary",
    nav=[
        ("Overview", "#"),
        ("Usage", "#", True),
        ("Billing", "#"),
        ("Support", "#"),
    ],
)

# ---------------------------------------------------------------------------
# Hero
# ---------------------------------------------------------------------------
sce_hero(
    "Your Energy at a Glance",
    f"Showing the last {n} months for {zone}.",
)

# ---------------------------------------------------------------------------
# Dismissable alert (session state demo)
# ---------------------------------------------------------------------------
if not st.session_state.alert_dismissed:
    col_alert, col_close = st.columns([10, 1])
    with col_alert:
        sce_callout(
            "Time-of-Use hours are 4–9 PM weekdays",
            "Shift heavy loads (laundry, dishwasher, EV charging) "
            "to off-peak hours to cut your bill.",
            kind="info",
        )
    with col_close:
        st.write("")  # vertical alignment nudge
        if st.button("✕", help="Dismiss", key="dismiss_alert"):
            st.session_state.alert_dismissed = True
            st.rerun()

# ---------------------------------------------------------------------------
# Summary metrics
# ---------------------------------------------------------------------------
total_kwh = sum(usage_data)
total_cost = sum(cost_data)
avg_monthly = total_kwh / n
peak_month = label_data[usage_data.index(max(usage_data))]

sce_metric_row([
    {
        "label": "Total Usage",
        "value": f"{total_kwh:,.0f} kWh",
        "sub": f"Last {n} months",
        "icon": "bolt",
    },
    {
        "label": "Total Cost",
        "value": f"${total_cost:,.0f}",
        "sub": f"Last {n} months",
        "icon": "users",
    },
    {
        "label": "Monthly Average",
        "value": f"{avg_monthly:,.0f} kWh",
        "sub": "Across the period",
        "icon": "clock",
    },
    {
        "label": "Peak Month",
        "value": peak_month,
        "sub": f"{max(usage_data):,.0f} kWh used",
        "icon": "map-pin",
    },
])

st.write("")

# ---------------------------------------------------------------------------
# Tabs — the main interactive surface
# ---------------------------------------------------------------------------
tab_usage, tab_billing, tab_compare, tab_calculator = st.tabs(
    ["📈 Usage Trends", "💰 Billing Breakdown", "🔄 Zone Compare", "🧮 Bill Estimator"]
)

# ── Tab 1: Usage Trends ────────────────────────────────────────────────────
with tab_usage:
    st.subheader("Monthly Energy Usage")

    # Toggle between chart types
    chart_type = st.radio(
        "View as",
        ["Line chart", "Bar chart"],
        horizontal=True,
        key="usage_chart_type",
    )

    chart_data = {m: v for m, v in zip(label_data, usage_data)}

    if chart_type == "Line chart":
        st.line_chart(chart_data, height=320)
    else:
        st.bar_chart(chart_data, height=320)

    # Expandable raw data
    with st.expander("View raw data"):
        rows = [{"Month": m, "kWh": f"{v:,.1f}"} for m, v in zip(label_data, usage_data)]
        st.dataframe(rows, use_container_width=True, hide_index=True)

# ── Tab 2: Billing Breakdown ───────────────────────────────────────────────
with tab_billing:
    st.subheader("Monthly Billing History")

    col_chart, col_info = st.columns([3, 1])

    with col_chart:
        st.bar_chart(
            {m: c for m, c in zip(label_data, cost_data)},
            height=300,
            color=BRAND,
        )

    with col_info:
        rates = RATE_PLANS[plan]
        st.markdown(
            f"""
            <div style="
              background: var(--sce-surface-primary);
              border: 1px solid var(--sce-edison-light-gray-300);
              border-radius: var(--sce-radius-md);
              padding: var(--sce-spacing-4);
            ">
              <p style="font-size:var(--sce-font-size-sm);
                        font-weight:600;
                        color:var(--sce-text-primary);
                        margin:0 0 var(--sce-spacing-2)">
                {plan}
              </p>
              <p style="font-size:var(--sce-font-size-sm);
                        color:var(--sce-text-secondary);margin:0">
                Baseline: <strong>${rates['baseline']:.2f}/kWh</strong>
              </p>
              <p style="font-size:var(--sce-font-size-sm);
                        color:var(--sce-text-secondary);margin:0">
                Off-peak: <strong>${rates['off_peak']:.2f}/kWh</strong>
              </p>
              <p style="font-size:var(--sce-font-size-sm);
                        color:var(--sce-text-secondary);margin:0">
                Peak: <strong>${rates['peak']:.2f}/kWh</strong>
              </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")
        avg_bill = total_cost / n
        status = "success" if avg_bill < 150 else ("warning" if avg_bill < 250 else "danger")
        st.markdown(
            f"Avg bill: {sce_badge(f'${avg_bill:,.0f}/mo', status)}",
            unsafe_allow_html=True,
        )

# ── Tab 3: Zone Compare ────────────────────────────────────────────────────
with tab_compare:
    st.subheader("Compare Zones")
    st.caption("Side-by-side average monthly kWh across service territories.")

    compare_zones = st.multiselect(
        "Select zones to compare",
        ZONES,
        default=ZONES[:3],
        key="compare_zones",
    )

    if compare_zones:
        compare_data: dict[str, list[float]] = {}
        for z in compare_zones:
            vals = _seed_usage(z, 12)
            compare_data[z] = vals

        # Build a simple dict of zone → avg for the bar chart
        avg_by_zone = {z: sum(v) / len(v) for z, v in compare_data.items()}
        st.bar_chart(avg_by_zone, height=300)

        cols = st.columns(len(compare_zones))
        for i, z in enumerate(compare_zones):
            avg = avg_by_zone[z]
            delta = avg - avg_by_zone.get(zone, avg)
            cols[i].metric(
                z,
                f"{avg:,.0f} kWh/mo",
                delta=f"{delta:+.0f} vs {zone}" if z != zone else None,
            )
    else:
        sce_callout("No zones selected", "Pick at least one zone above.", kind="warning")

# ── Tab 4: Bill Estimator ──────────────────────────────────────────────────
with tab_calculator:
    st.subheader("Monthly Bill Estimator")
    st.caption(
        "Add appliances, set daily usage, and pick a rate plan "
        "to estimate your monthly cost."
    )

    with st.form("estimator_form"):
        est_plan = st.selectbox(
            "Rate plan",
            list(RATE_PLANS.keys()),
            index=list(RATE_PLANS.keys()).index(plan),
            key="est_plan",
        )

        st.markdown("**Appliance usage**")
        est_cols = st.columns(2)
        hours_by_appliance: dict[str, float] = {}

        for idx, (appliance, watts) in enumerate(APPLIANCES.items()):
            col = est_cols[idx % 2]
            h = col.number_input(
                f"{appliance} ({watts}W)",
                min_value=0.0,
                max_value=24.0,
                value=2.0 if watts > 1000 else 4.0,
                step=0.5,
                key=f"est_{appliance}",
            )
            hours_by_appliance[appliance] = h

        submitted = st.form_submit_button("Estimate my bill", type="primary")

    if submitted:
        rates = RATE_PLANS[est_plan]
        blended_rate = (rates["baseline"] + rates["off_peak"] + rates["peak"]) / 3

        # kWh = Watts × hours/day × 30 days / 1000
        total_kwh_est = sum(
            watts * hours_by_appliance[name] * 30 / 1000
            for name, watts in APPLIANCES.items()
        )
        estimated_cost = total_kwh_est * blended_rate
        st.session_state.calc_result = (total_kwh_est, estimated_cost, est_plan)

    if st.session_state.calc_result:
        kwh_est, cost_est, result_plan = st.session_state.calc_result
        r_cols = st.columns(3)
        r_cols[0].metric("Estimated usage", f"{kwh_est:,.0f} kWh/mo")
        r_cols[1].metric("Estimated bill", f"${cost_est:,.2f}/mo")
        r_cols[2].metric("Rate plan", result_plan.split("(")[0].strip())

        if cost_est < 100:
            sce_callout("Great efficiency!", "Your estimated bill is below average.", kind="success")
        elif cost_est > 300:
            sce_callout(
                "High usage detected",
                "Consider shifting EV charging and laundry to off-peak hours (9 PM – 4 PM).",
                kind="warning",
            )

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
sce_footer()

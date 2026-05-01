"""
ITGC Control Testing Workpaper — User Login System
A comprehensive Streamlit application for IT General Controls audit testing.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from io import BytesIO
from datetime import datetime
import math

from data.controls import CONTROLS

# ── Page Configuration ──────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ITGC Control Testing",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Import Google Font ────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

/* ── Root variables ────────────────────────────────── */
:root {
    --bg-primary: #0d1117;
    --bg-secondary: #161b22;
    --bg-card: #1c2333;
    --border-color: #30363d;
    --text-primary: #e6edf3;
    --text-secondary: #8b949e;
    --accent-blue: #58a6ff;
    --accent-purple: #bc8cff;
    --green: #2ea043;
    --green-bg: #0d2818;
    --green-border: #238636;
    --yellow: #d29922;
    --yellow-bg: #2d1f00;
    --yellow-border: #9e6a03;
    --red: #f85149;
    --red-bg: #3d1117;
    --red-border: #da3633;
}

/* ── Global ────────────────────────────────────────── */
.stApp {
    background: var(--bg-primary) !important;
    color: var(--text-primary) !important;
    font-family: 'Inter', -apple-system, sans-serif !important;
}

/* ── Sidebar ───────────────────────────────────────── */
section[data-testid="stSidebar"] {
    background: var(--bg-secondary) !important;
    border-right: 1px solid var(--border-color) !important;
}
section[data-testid="stSidebar"] .stMarkdown p,
section[data-testid="stSidebar"] .stMarkdown h1,
section[data-testid="stSidebar"] .stMarkdown h2,
section[data-testid="stSidebar"] .stMarkdown h3 {
    color: var(--text-primary) !important;
}

/* ── Metric cards ──────────────────────────────────── */
div[data-testid="stMetric"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: 12px !important;
    padding: 16px 20px !important;
}
div[data-testid="stMetric"] label {
    color: var(--text-secondary) !important;
}
div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
    color: var(--text-primary) !important;
    font-weight: 700 !important;
}

/* ── Tabs ──────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
    gap: 4px;
    background: var(--bg-secondary);
    border-radius: 12px;
    padding: 4px;
    border: 1px solid var(--border-color);
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px !important;
    color: var(--text-secondary) !important;
    font-weight: 500 !important;
    padding: 8px 16px !important;
}
.stTabs [aria-selected="true"] {
    background: var(--bg-card) !important;
    color: var(--accent-blue) !important;
    border: 1px solid var(--border-color) !important;
}

/* ── Expanders ─────────────────────────────────────── */
.streamlit-expanderHeader {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: 10px !important;
    color: var(--text-primary) !important;
    font-weight: 600 !important;
}
div[data-testid="stExpander"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: 10px !important;
}

/* ── Dataframes ────────────────────────────────────── */
.stDataFrame {
    border-radius: 10px !important;
    overflow: hidden !important;
}

/* ── Control ID monospace ──────────────────────────── */
.control-id {
    font-family: 'JetBrains Mono', monospace;
    font-weight: 600;
    color: var(--accent-blue);
    font-size: 0.95rem;
}

/* ── Rating badges ─────────────────────────────────── */
.badge {
    display: inline-block;
    padding: 4px 14px;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}
.badge-effective {
    background: var(--green-bg);
    color: #3fb950;
    border: 1px solid var(--green-border);
}
.badge-partial {
    background: var(--yellow-bg);
    color: #d29922;
    border: 1px solid var(--yellow-border);
}
.badge-ineffective {
    background: var(--red-bg);
    color: #f85149;
    border: 1px solid var(--red-border);
}

/* ── Header banner ─────────────────────────────────── */
.header-banner {
    background: linear-gradient(135deg, #1a1f35 0%, #0f1923 50%, #1a1230 100%);
    border: 1px solid var(--border-color);
    border-radius: 16px;
    padding: 32px 36px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}
.header-banner::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #58a6ff, #bc8cff, #f778ba);
}
.header-banner h1 {
    color: var(--text-primary) !important;
    font-size: 1.85rem !important;
    font-weight: 800 !important;
    margin: 0 0 6px 0 !important;
    letter-spacing: -0.5px;
}
.header-subtitle {
    color: var(--text-secondary);
    font-size: 0.9rem;
    display: flex;
    flex-wrap: wrap;
    gap: 8px 20px;
}
.header-subtitle span {
    display: inline-flex;
    align-items: center;
    gap: 6px;
}

/* ── Info / Warning / Success / Error boxes ────────── */
.info-box {
    background: #0c2d4a;
    border-left: 4px solid var(--accent-blue);
    border-radius: 8px;
    padding: 16px 20px;
    color: var(--text-primary);
    margin: 12px 0;
}
.warning-box {
    background: var(--yellow-bg);
    border-left: 4px solid var(--yellow);
    border-radius: 8px;
    padding: 16px 20px;
    color: var(--text-primary);
    margin: 12px 0;
}
.success-box {
    background: var(--green-bg);
    border-left: 4px solid var(--green);
    border-radius: 8px;
    padding: 16px 20px;
    color: var(--text-primary);
    margin: 12px 0;
}
.error-box {
    background: var(--red-bg);
    border-left: 4px solid var(--red);
    border-radius: 8px;
    padding: 16px 20px;
    color: var(--text-primary);
    margin: 12px 0;
}

/* ── Styled description block ──────────────────────── */
.desc-block {
    background: var(--bg-secondary);
    border: 1px solid var(--border-color);
    border-radius: 8px;
    padding: 14px 18px;
    color: var(--text-secondary);
    font-size: 0.9rem;
    line-height: 1.6;
    margin: 8px 0;
}

/* ── Summary card row ──────────────────────────────── */
.summary-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 14px;
    padding: 22px 26px;
    text-align: center;
}
.summary-card .sc-value {
    font-size: 2.4rem;
    font-weight: 800;
    line-height: 1;
}
.summary-card .sc-label {
    font-size: 0.85rem;
    color: var(--text-secondary);
    margin-top: 6px;
    font-weight: 500;
}

/* ── Opinion box ───────────────────────────────────── */
.opinion-box {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    border: 1px solid #30363d;
    border-left: 5px solid var(--yellow);
    border-radius: 12px;
    padding: 24px 28px;
    margin: 20px 0;
}
.opinion-box h3 {
    color: var(--yellow) !important;
    margin: 0 0 12px 0 !important;
    font-size: 1.1rem !important;
}
.opinion-box p {
    color: var(--text-secondary) !important;
    line-height: 1.7;
    margin: 0;
}

/* ── Section label ─────────────────────────────────── */
.section-label {
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
    color: var(--text-secondary);
    letter-spacing: 1.2px;
    margin-bottom: 4px;
}

/* ── Download button ───────────────────────────────── */
.stDownloadButton > button {
    background: linear-gradient(135deg, #238636 0%, #2ea043 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 12px 28px !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    transition: all 0.2s ease !important;
}
.stDownloadButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 16px rgba(46,160,67,0.3) !important;
}

/* ── Selectbox / inputs styling ────────────────────── */
div[data-baseweb="select"] {
    border-radius: 8px !important;
}

/* ── Scrollbar ─────────────────────────────────────── */
::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: var(--bg-primary); }
::-webkit-scrollbar-thumb { background: var(--border-color); border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: var(--text-secondary); }
</style>
""", unsafe_allow_html=True)


# ── Helper Functions ─────────────────────────────────────────────────────────────
def badge(rating: str) -> str:
    """Return an HTML badge for a rating string."""
    r = rating.upper().strip()
    if r == "EFFECTIVE":
        return '<span class="badge badge-effective">✓ Effective</span>'
    elif r == "PARTIALLY EFFECTIVE":
        return '<span class="badge badge-partial">⚠ Partially Effective</span>'
    else:
        return '<span class="badge badge-ineffective">✗ Ineffective</span>'


def overall_rating(tod: str, toe: str) -> str:
    """Derive overall rating from ToD and ToE ratings."""
    ratings = [tod.upper().strip(), toe.upper().strip()]
    if "INEFFECTIVE" in ratings:
        return "INEFFECTIVE"
    if "PARTIALLY EFFECTIVE" in ratings:
        return "PARTIALLY EFFECTIVE"
    return "EFFECTIVE"


def rating_priority(rating: str) -> str:
    """Return priority label based on rating."""
    r = rating.upper().strip()
    if r == "INEFFECTIVE":
        return "High"
    elif r == "PARTIALLY EFFECTIVE":
        return "Medium"
    return "Low"


def calc_sample_size(population: int, confidence: float) -> int:
    """Audit sampling formula: n = (Z^2 * p * (1-p)) / e^2, adjusted for finite population."""
    z_map = {90: 1.645, 95: 1.96, 99: 2.576}
    z = z_map.get(int(confidence), 1.96)
    p = 0.5
    e = 0.05
    n_inf = (z ** 2 * p * (1 - p)) / (e ** 2)
    # Finite population correction
    n = n_inf / (1 + (n_inf - 1) / population) if population > 0 else 0
    return math.ceil(n)


def build_df() -> pd.DataFrame:
    """Build a pandas DataFrame from CONTROLS list."""
    rows = []
    for c in CONTROLS:
        rows.append({
            "Control ID": c["control_id"],
            "Control Name": c["control_name"],
            "Domain": c["domain"],
            "Type": c["control_type"],
            "Frequency": c["frequency"],
            "Population": c["toe_population"],
            "Sample": c["toe_sample_size"],
            "ToD Rating": c["tod_rating"],
            "ToE Rating": c["toe_rating"],
            "Overall": overall_rating(c["tod_rating"], c["toe_rating"]),
            "Exceptions": c["toe_exceptions"],
            "Exception Rate": c["toe_exception_rate"],
        })
    return pd.DataFrame(rows)


def filter_controls(controls, domain_filter, rating_filter, type_filter):
    """Apply sidebar filters to the controls list."""
    filtered = controls
    if domain_filter != "All":
        filtered = [c for c in filtered if c["domain"] == domain_filter]
    if rating_filter != "All":
        filtered = [c for c in filtered if
                    overall_rating(c["tod_rating"], c["toe_rating"]).upper() == rating_filter.upper()]
    if type_filter != "All":
        filtered = [c for c in filtered if c["control_type"] == type_filter]
    return filtered


def generate_excel(df: pd.DataFrame, controls: list) -> bytes:
    """Generate a formatted Excel workbook with 4 sheets."""
    output = BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

        # Color definitions
        header_fill = PatternFill(start_color="1F3864", end_color="1F3864", fill_type="solid")
        header_font = Font(name="Calibri", bold=True, color="FFFFFF", size=11)
        green_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
        yellow_fill = PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid")
        red_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
        thin_border = Border(
            left=Side(style="thin"), right=Side(style="thin"),
            top=Side(style="thin"), bottom=Side(style="thin")
        )

        def rating_fill(val: str):
            v = val.upper().strip()
            if v == "EFFECTIVE":
                return green_fill
            elif v == "PARTIALLY EFFECTIVE":
                return yellow_fill
            return red_fill

        def style_sheet(ws, header_row=1):
            """Apply standard styling to a worksheet."""
            for cell in ws[header_row]:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
                cell.border = thin_border

            for row in ws.iter_rows(min_row=header_row + 1, max_row=ws.max_row):
                for cell in row:
                    cell.border = thin_border
                    cell.alignment = Alignment(vertical="top", wrap_text=True)
                    cell.font = Font(name="Calibri", size=10)

            # Auto column widths
            for col in ws.columns:
                max_len = 0
                col_letter = col[0].column_letter
                for cell in col:
                    val = str(cell.value) if cell.value else ""
                    max_len = max(max_len, min(len(val), 50))
                ws.column_dimensions[col_letter].width = max(max_len + 4, 12)

            ws.freeze_panes = ws.cell(row=header_row + 1, column=1).coordinate

        # ── Sheet 1: Cover ──────────────────────────────
        cover_data = pd.DataFrame({
            "Field": ["Audit Title", "System Under Review", "Audit Period",
                      "Auditor", "Status", "Controls Tested", "Date Generated",
                      "Scope"],
            "Value": [
                "ITGC Control Testing Workpaper",
                "User Login System",
                "January – June 2025",
                "IT Audit Team",
                "DRAFT",
                str(len(controls)),
                datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Access Management, Authentication, Monitoring"
            ]
        })
        cover_data.to_excel(writer, sheet_name="Cover", index=False)
        style_sheet(writer.sheets["Cover"])

        # ── Sheet 2: ToD – Test of Design ───────────────
        tod_rows = []
        for c in controls:
            tod_rows.append({
                "Control ID": c["control_id"],
                "Control Name": c["control_name"],
                "Domain": c["domain"],
                "Objective": c["objective"],
                "Description": c["description"],
                "Control Type": c["control_type"],
                "Frequency": c["frequency"],
                "Evidence Reviewed": c["tod_evidence"],
                "Criteria Met": c["tod_criteria_met"],
                "ToD Notes": c["tod_notes"],
                "ToD Rating": c["tod_rating"],
            })
        tod_df = pd.DataFrame(tod_rows)
        tod_df.to_excel(writer, sheet_name="ToD - Test of Design", index=False)
        ws_tod = writer.sheets["ToD - Test of Design"]
        style_sheet(ws_tod)
        # Color rating column
        rating_col_idx = 11  # Column K
        for row_idx in range(2, len(tod_rows) + 2):
            cell = ws_tod.cell(row=row_idx, column=rating_col_idx)
            if cell.value:
                cell.fill = rating_fill(str(cell.value))

        # ── Sheet 3: ToE – Test of Effectiveness ───────
        toe_rows = []
        for c in controls:
            toe_rows.append({
                "Control ID": c["control_id"],
                "Control Name": c["control_name"],
                "Domain": c["domain"],
                "Testing Period": c["toe_period"],
                "Population": c["toe_population"],
                "Sample Size": c["toe_sample_size"],
                "Sampling Method": c["toe_sampling_method"],
                "Test Procedure": c["toe_procedure"],
                "Exceptions": c["toe_exceptions"],
                "Exception Rate": c["toe_exception_rate"],
                "Root Cause": c["toe_root_cause"],
                "Mgmt Response": c["toe_mgmt_response"],
                "ToE Rating": c["toe_rating"],
            })
        toe_df = pd.DataFrame(toe_rows)
        toe_df.to_excel(writer, sheet_name="ToE - Test of Effectiveness", index=False)
        ws_toe = writer.sheets["ToE - Test of Effectiveness"]
        style_sheet(ws_toe)
        rating_col_idx = 13  # Column M
        for row_idx in range(2, len(toe_rows) + 2):
            cell = ws_toe.cell(row=row_idx, column=rating_col_idx)
            if cell.value:
                cell.fill = rating_fill(str(cell.value))

        # ── Sheet 4: Summary ────────────────────────────
        summary_rows = []
        for c in controls:
            ov = overall_rating(c["tod_rating"], c["toe_rating"])
            summary_rows.append({
                "Control ID": c["control_id"],
                "Control Name": c["control_name"],
                "Domain": c["domain"],
                "Type": c["control_type"],
                "ToD Rating": c["tod_rating"],
                "ToE Rating": c["toe_rating"],
                "Overall Rating": ov,
                "Priority": rating_priority(ov),
            })
        summary_df = pd.DataFrame(summary_rows)
        summary_df.to_excel(writer, sheet_name="Summary", index=False, startrow=0)
        ws_sum = writer.sheets["Summary"]
        style_sheet(ws_sum)
        # Color rating columns (E, F, G = 5, 6, 7)
        for col_idx in [5, 6, 7]:
            for row_idx in range(2, len(summary_rows) + 2):
                cell = ws_sum.cell(row=row_idx, column=col_idx)
                if cell.value:
                    cell.fill = rating_fill(str(cell.value))

        # Overall opinion text
        opinion_row = len(summary_rows) + 3
        ws_sum.cell(row=opinion_row, column=1, value="Overall Audit Opinion:").font = Font(bold=True, size=11)
        ws_sum.merge_cells(start_row=opinion_row + 1, start_column=1,
                           end_row=opinion_row + 1, end_column=8)
        ws_sum.cell(row=opinion_row + 1, column=1, value=(
            "PARTIALLY EFFECTIVE — Of 7 controls tested, 2 are Effective and 5 are Partially Effective. "
            "No controls rated Ineffective. Key risk areas: MFA enrollment gaps (CTL-003), "
            "overdue privileged access reviews (CTL-005), and JML SLA breaches (CTL-007). "
            "Management has committed to remediation. Follow-up review recommended Q4 2025."
        )).alignment = Alignment(wrap_text=True)

    return output.getvalue()


# ── Build data ───────────────────────────────────────────────────────────────────
df = build_df()
effective_count = len([c for c in CONTROLS if overall_rating(c["tod_rating"], c["toe_rating"]) == "EFFECTIVE"])
partial_count = len([c for c in CONTROLS if overall_rating(c["tod_rating"], c["toe_rating"]) == "PARTIALLY EFFECTIVE"])
ineffective_count = len([c for c in CONTROLS if overall_rating(c["tod_rating"], c["toe_rating"]) == "INEFFECTIVE"])


# ── Header ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-banner">
    <h1>📋 ITGC Control Testing Workpaper</h1>
    <div class="header-subtitle">
        <span>🖥️ <strong>System:</strong> User Login System</span>
        <span>👤 <strong>Auditor:</strong> IT Audit Team</span>
        <span>📅 <strong>Period:</strong> Jan – Jun 2025</span>
        <span>📌 <strong>Status:</strong> DRAFT</span>
    </div>
</div>
""", unsafe_allow_html=True)


# ── Sidebar ──────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🔍 Filters & Navigation")
    st.markdown("---")

    domain_filter = st.selectbox(
        "Control Domain",
        ["All", "Access Management", "Authentication", "Monitoring"],
        index=0,
    )
    rating_filter = st.selectbox(
        "Rating Filter",
        ["All", "EFFECTIVE", "PARTIALLY EFFECTIVE", "INEFFECTIVE"],
        index=0,
    )
    type_filter = st.selectbox(
        "Control Type",
        ["All", "Preventive", "Detective"],
        index=0,
    )

    st.markdown("---")
    st.metric("Controls Tested", 7)
    st.metric("Effective", effective_count)
    st.metric("Partially Effective", partial_count)
    st.metric("Ineffective", ineffective_count)

    # ── Audit Sampling Simulator ─────────────────────
    st.markdown("---")
    st.markdown("## 🎲 Sampling Calculator")
    sim_pop = st.number_input("Population Size", min_value=1, value=680, step=1)
    sim_conf = st.selectbox("Confidence Level (%)", [90, 95, 99], index=1)
    sim_method = st.selectbox("Sampling Method", ["Random", "Systematic", "Judgmental"])

    if st.button("Calculate Sample Size", use_container_width=True):
        result = calc_sample_size(sim_pop, sim_conf)
        st.metric("Recommended Sample", result)
        st.caption(f"Z={ {90: 1.645, 95: 1.96, 99: 2.576}[sim_conf] }, p=0.5, e=5%, Population={sim_pop}")

# Apply filters
filtered = filter_controls(CONTROLS, domain_filter, rating_filter, type_filter)

# ── Main Tabs ────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Summary Dashboard",
    "🔬 Test of Design (ToD)",
    "🧪 Test of Effectiveness (ToE)",
    "📝 Workpaper Index",
    "📤 Export Workpaper",
])


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 1 — Summary Dashboard
# ═══════════════════════════════════════════════════════════════════════════════
with tab1:
    # ── Metric cards ────────────────────────────────
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Total Controls", len(CONTROLS))
    with c2:
        st.metric("Effective", effective_count, delta=f"{effective_count}", delta_color="normal")
    with c3:
        st.metric("Partially Effective", partial_count, delta=f"{partial_count}", delta_color="off")
    with c4:
        st.metric("Ineffective", ineffective_count,
                  delta=f"{ineffective_count}" if ineffective_count > 0 else "0",
                  delta_color="inverse" if ineffective_count > 0 else "off")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Charts row ──────────────────────────────────
    chart_col1, chart_col2 = st.columns([1, 1.5])

    with chart_col1:
        # Donut chart
        labels = ["Effective", "Partially Effective", "Ineffective"]
        values = [effective_count, partial_count, ineffective_count]
        colors = ["#2ea043", "#d29922", "#f85149"]

        fig_donut = go.Figure(data=[go.Pie(
            labels=labels,
            values=values,
            hole=0.65,
            marker=dict(colors=colors, line=dict(color="#0d1117", width=3)),
            textinfo="label+value",
            textfont=dict(size=13, color="white"),
            hovertemplate="<b>%{label}</b><br>Count: %{value}<br>Percentage: %{percent}<extra></extra>",
        )])
        fig_donut.update_layout(
            title=dict(text="Control Ratings Distribution", font=dict(color="#e6edf3", size=16)),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#8b949e"),
            legend=dict(font=dict(color="#e6edf3")),
            height=380,
            margin=dict(t=50, b=20, l=20, r=20),
            annotations=[dict(
                text=f"<b>{len(CONTROLS)}</b><br><span style='font-size:12px'>Total</span>",
                x=0.5, y=0.5, font=dict(size=28, color="#e6edf3"),
                showarrow=False,
            )]
        )
        st.plotly_chart(fig_donut, use_container_width=True)

    with chart_col2:
        # Grouped bar chart — ToD vs ToE
        rating_map = {"EFFECTIVE": 3, "PARTIALLY EFFECTIVE": 2, "INEFFECTIVE": 1}
        ctl_ids = [c["control_id"] for c in CONTROLS]
        tod_values = [rating_map.get(c["tod_rating"].upper().strip(), 0) for c in CONTROLS]
        toe_values = [rating_map.get(c["toe_rating"].upper().strip(), 0) for c in CONTROLS]

        fig_bar = go.Figure()
        fig_bar.add_trace(go.Bar(
            name="ToD Rating", x=ctl_ids, y=tod_values,
            marker_color="#58a6ff", marker_line=dict(width=0),
            hovertemplate="<b>%{x}</b><br>ToD: %{customdata}<extra></extra>",
            customdata=[c["tod_rating"] for c in CONTROLS],
        ))
        fig_bar.add_trace(go.Bar(
            name="ToE Rating", x=ctl_ids, y=toe_values,
            marker_color="#bc8cff", marker_line=dict(width=0),
            hovertemplate="<b>%{x}</b><br>ToE: %{customdata}<extra></extra>",
            customdata=[c["toe_rating"] for c in CONTROLS],
        ))
        fig_bar.update_layout(
            barmode="group",
            title=dict(text="ToD Rating vs ToE Rating by Control", font=dict(color="#e6edf3", size=16)),
            xaxis=dict(title="", tickfont=dict(color="#e6edf3", family="JetBrains Mono")),
            yaxis=dict(
                title="Rating", tickvals=[1, 2, 3],
                ticktext=["Ineffective", "Partial", "Effective"],
                tickfont=dict(color="#8b949e"), range=[0, 3.5],
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#8b949e"),
            legend=dict(font=dict(color="#e6edf3"), orientation="h", y=-0.15),
            height=380,
            margin=dict(t=50, b=50, l=60, r=20),
        )
        fig_bar.update_xaxes(showgrid=False)
        fig_bar.update_yaxes(showgrid=True, gridcolor="#21262d")
        st.plotly_chart(fig_bar, use_container_width=True)

    # ── Overall Audit Opinion ───────────────────────
    st.markdown("""
    <div class="opinion-box">
        <h3>⚠️ Overall Audit Opinion: PARTIALLY EFFECTIVE</h3>
        <p>
            Of <strong>7 controls</strong> tested, <strong>2 controls are Effective</strong> and
            <strong>5 are Partially Effective</strong>. No controls were rated Ineffective.<br><br>
            <strong>Key risk areas:</strong> MFA enrollment gaps (<span class="control-id">CTL-003</span>),
            overdue privileged access reviews (<span class="control-id">CTL-005</span>),
            and JML SLA breaches (<span class="control-id">CTL-007</span>).<br><br>
            Management has committed to remediation actions with defined target dates.
            <strong>Follow-up review recommended Q4 2025.</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ── Summary table ───────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### 📋 Control Summary Matrix")

    summary_table_data = []
    for c in CONTROLS:
        ov = overall_rating(c["tod_rating"], c["toe_rating"])
        summary_table_data.append({
            "Control ID": c["control_id"],
            "Control Name": c["control_name"],
            "Domain": c["domain"],
            "Type": c["control_type"],
            "ToD Rating": c["tod_rating"],
            "ToE Rating": c["toe_rating"],
            "Overall": ov,
            "Priority": rating_priority(ov),
        })

    summary_df_display = pd.DataFrame(summary_table_data)
    st.dataframe(
        summary_df_display,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Control ID": st.column_config.TextColumn(width="small"),
            "Priority": st.column_config.TextColumn(width="small"),
        },
    )


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 2 — Test of Design (ToD)
# ═══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("""
    <div class="info-box">
        <strong>🔬 Test of Design (ToD)</strong> evaluates whether the control is <em>suitably designed</em>
        to achieve its objective. This includes reviewing policy documentation, system configurations,
        and process workflows to confirm controls exist, are documented, and are aligned with frameworks
        such as NIST and ISO 27001.
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    for c in filtered:
        rating_badge = badge(c["tod_rating"])
        with st.expander(f"🔹 [{c['control_id']}] {c['control_name']}  —  {c['tod_rating']}", expanded=False):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f'<div class="section-label">CONTROL OBJECTIVE</div>', unsafe_allow_html=True)
                st.markdown(c["objective"])
            with col2:
                st.markdown(f'<div class="section-label">TYPE & FREQUENCY</div>', unsafe_allow_html=True)
                st.markdown(f"**{c['control_type']}** — {c['frequency']}")
            with col3:
                st.markdown(f'<div class="section-label">DOMAIN</div>', unsafe_allow_html=True)
                st.markdown(f"**{c['domain']}**")

            st.markdown("---")
            st.markdown(f'<div class="section-label">DESCRIPTION</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="desc-block">{c["description"]}</div>', unsafe_allow_html=True)

            st.markdown(f'<div class="section-label">CRITERIA MET</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="desc-block">{c["tod_criteria_met"]}</div>', unsafe_allow_html=True)

            st.markdown(f'<div class="section-label">EVIDENCE REVIEWED</div>', unsafe_allow_html=True)
            evidence_items = [e.strip() for e in c["tod_evidence"].split(";")]
            for ev in evidence_items:
                st.markdown(f"- 📄 {ev}")

            st.markdown("---")
            st.markdown(f'<div class="section-label">ToD NOTES</div>', unsafe_allow_html=True)
            if c["tod_rating"] == "EFFECTIVE":
                st.markdown(f'<div class="success-box">✅ {c["tod_notes"]}</div>', unsafe_allow_html=True)
            elif c["tod_rating"] == "PARTIALLY EFFECTIVE":
                st.markdown(f'<div class="warning-box">⚠️ {c["tod_notes"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="error-box">❌ {c["tod_notes"]}</div>', unsafe_allow_html=True)

            st.markdown(f'<div class="section-label">ToD RATING</div>', unsafe_allow_html=True)
            st.markdown(rating_badge, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 3 — Test of Effectiveness (ToE)
# ═══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("""
    <div class="info-box">
        <strong>🧪 Test of Effectiveness (ToE)</strong> evaluates whether the control <em>operated effectively</em>
        throughout the audit period. This involves selecting samples from the testing population,
        performing test procedures, and documenting any exceptions or deviations found.
        Sampling methods are selected based on risk assessment and population characteristics.
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    for c in filtered:
        rating_badge = badge(c["toe_rating"])
        with st.expander(f"🔹 [{c['control_id']}] {c['control_name']}  —  {c['toe_rating']}", expanded=False):
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.markdown(f'<div class="section-label">TESTING PERIOD</div>', unsafe_allow_html=True)
                st.markdown(f"**{c['toe_period']}**")
            with col2:
                st.markdown(f'<div class="section-label">POPULATION SIZE</div>', unsafe_allow_html=True)
                st.markdown(f"**{c['toe_population']}**")
            with col3:
                st.markdown(f'<div class="section-label">SAMPLE SIZE</div>', unsafe_allow_html=True)
                st.markdown(f"**{c['toe_sample_size']}**")
            with col4:
                st.markdown(f'<div class="section-label">SAMPLING METHOD</div>', unsafe_allow_html=True)
                st.markdown(f"**{c['toe_sampling_method']}**")

            st.markdown("---")
            st.markdown(f'<div class="section-label">TEST PROCEDURE</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="desc-block">{c["toe_procedure"]}</div>', unsafe_allow_html=True)

            st.markdown("---")
            m1, m2 = st.columns(2)
            with m1:
                st.metric("Exceptions Found", c["toe_exceptions"])
            with m2:
                rate_pct = f"{c['toe_exception_rate']:.0%}"
                st.metric(
                    "Exception Rate",
                    rate_pct,
                    delta=rate_pct if c["toe_exception_rate"] > 0 else None,
                    delta_color="inverse" if c["toe_exception_rate"] > 0 else "off",
                )

            if c["toe_exceptions"] > 0:
                st.markdown(f'<div class="section-label">ROOT CAUSE</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="warning-box">⚠️ {c["toe_root_cause"]}</div>', unsafe_allow_html=True)

            st.markdown(f'<div class="section-label">MANAGEMENT RESPONSE</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="info-box">💬 {c["toe_mgmt_response"]}</div>', unsafe_allow_html=True)

            st.markdown(f'<div class="section-label">ToE RATING</div>', unsafe_allow_html=True)
            st.markdown(rating_badge, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 4 — Workpaper Index
# ═══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown("#### 📝 Master Control Index")
    st.markdown("<br>", unsafe_allow_html=True)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Control ID": st.column_config.TextColumn(width="small"),
            "Exception Rate": st.column_config.ProgressColumn(
                "Exception Rate", format="%.0f%%", min_value=0, max_value=1,
            ),
        },
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Exception bar chart ─────────────────────────
    chart_col_a, chart_col_b = st.columns(2)

    with chart_col_a:
        exc_df = df[df["Exceptions"] > 0].sort_values("Exceptions", ascending=True)
        fig_exc = go.Figure(go.Bar(
            x=exc_df["Exceptions"],
            y=exc_df["Control ID"] + " — " + exc_df["Control Name"],
            orientation="h",
            marker=dict(
                color=exc_df["Exceptions"],
                colorscale=[[0, "#d29922"], [1, "#f85149"]],
                line=dict(width=0),
            ),
            text=exc_df["Exceptions"],
            textposition="outside",
            textfont=dict(color="#e6edf3", size=13, family="JetBrains Mono"),
            hovertemplate="<b>%{y}</b><br>Exceptions: %{x}<extra></extra>",
        ))
        fig_exc.update_layout(
            title=dict(text="Exceptions by Control", font=dict(color="#e6edf3", size=16)),
            xaxis=dict(title="Exceptions", tickfont=dict(color="#8b949e"), showgrid=True, gridcolor="#21262d"),
            yaxis=dict(tickfont=dict(color="#e6edf3", size=11), automargin=True),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=360,
            margin=dict(t=50, b=40, l=10, r=40),
        )
        st.plotly_chart(fig_exc, use_container_width=True)

    with chart_col_b:
        # Scatter: Population vs Sample
        fig_scatter = go.Figure(go.Scatter(
            x=df["Population"],
            y=df["Sample"],
            mode="markers+text",
            text=df["Control ID"],
            textposition="top center",
            textfont=dict(color="#e6edf3", size=10, family="JetBrains Mono"),
            marker=dict(
                size=df["Exceptions"].apply(lambda x: max(x * 12, 10)),
                color=df["Exception Rate"],
                colorscale=[[0, "#2ea043"], [0.5, "#d29922"], [1, "#f85149"]],
                colorbar=dict(title="Exc Rate", tickfont=dict(color="#8b949e")),
                line=dict(width=1, color="#30363d"),
                opacity=0.85,
            ),
            hovertemplate=(
                "<b>%{text}</b><br>"
                "Population: %{x}<br>"
                "Sample: %{y}<br>"
                "Exceptions: %{customdata}<extra></extra>"
            ),
            customdata=df["Exceptions"],
        ))
        fig_scatter.update_layout(
            title=dict(text="Population vs Sample Size", font=dict(color="#e6edf3", size=16)),
            xaxis=dict(title="Population Size", tickfont=dict(color="#8b949e"),
                      showgrid=True, gridcolor="#21262d"),
            yaxis=dict(title="Sample Size", tickfont=dict(color="#8b949e"),
                      showgrid=True, gridcolor="#21262d"),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=360,
            margin=dict(t=50, b=50, l=60, r=20),
        )
        st.plotly_chart(fig_scatter, use_container_width=True)


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 5 — Export Workpaper
# ═══════════════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown("""
    <div class="info-box">
        <strong>📤 Export Workpaper</strong> — Download the full ITGC Control Testing Workpaper as a
        professionally formatted Excel file. The workbook includes 4 sheets:<br>
        <strong>1.</strong> Cover (audit metadata) &nbsp;|&nbsp;
        <strong>2.</strong> ToD – Test of Design &nbsp;|&nbsp;
        <strong>3.</strong> ToE – Test of Effectiveness &nbsp;|&nbsp;
        <strong>4.</strong> Summary & Overall Opinion
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### 📋 Export Preview")

    preview_data = []
    for c in CONTROLS:
        ov = overall_rating(c["tod_rating"], c["toe_rating"])
        preview_data.append({
            "Control ID": c["control_id"],
            "Control Name": c["control_name"],
            "Domain": c["domain"],
            "Type": c["control_type"],
            "ToD": c["tod_rating"],
            "ToE": c["toe_rating"],
            "Overall": ov,
            "Exceptions": c["toe_exceptions"],
            "Exception Rate": c["toe_exception_rate"],
        })
    st.dataframe(pd.DataFrame(preview_data), use_container_width=True, hide_index=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Generate and offer download
    excel_bytes = generate_excel(df, CONTROLS)

    col_dl, col_info = st.columns([1, 2])
    with col_dl:
        st.download_button(
            label="📥 Download Excel Workpaper",
            data=excel_bytes,
            file_name=f"ITGC_Control_Testing_Workpaper_{datetime.now().strftime('%Y%m%d')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )
    with col_info:
        st.markdown(f"""
        <div class="desc-block">
            <strong>File details:</strong><br>
            • 4 worksheets with formatted headers and color-coded ratings<br>
            • Frozen top rows for easy scrolling<br>
            • Auto-adjusted column widths<br>
            • Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}
        </div>
        """, unsafe_allow_html=True)


# ── Footer ───────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style="text-align:center; color:#484f58; font-size:0.8rem; padding:12px 0 24px 0;">
    ITGC Control Testing Workpaper — User Login System &nbsp;|&nbsp;
    Generated by IT Audit Team &nbsp;|&nbsp;
    Classification: CONFIDENTIAL &nbsp;|&nbsp;
    {date}
</div>
""".format(date=datetime.now().strftime("%B %d, %Y")), unsafe_allow_html=True)

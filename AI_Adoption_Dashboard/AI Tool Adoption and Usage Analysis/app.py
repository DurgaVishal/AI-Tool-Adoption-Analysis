
import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AI Tool Adoption & Usage Analysis",
    page_icon="🤖",
    layout="wide"
)

# =====================================================
# 2. CUSTOM DESIGN
# =====================================================

st.markdown("""
<style>
.stApp {
    background: #F1F5F9;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

[data-testid="stSidebar"] {
    background: #101B35;
    border-right: 1px solid #263653;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] label {
    color: #CBD5E1 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #1E2D49;
    border: 1px solid #40516F;
    border-radius: 9px;
}

[data-testid="stSidebar"] [data-baseweb="tag"] {
    background: #3B82F6;
}

h1, h2, h3 {
    color: #172B4D !important;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #475569;
}

[data-testid="stCaptionContainer"] p {
    color: #64748B !important;
}

/* Header */
.dashboard-header {
    background: linear-gradient(
        120deg,
        #101B35 0%,
        #1D3762 60%,
        #315B91 100%
    );
    padding: 32px;
    border-radius: 18px;
    margin-bottom: 25px;
    box-shadow: 0 8px 24px rgba(16, 27, 53, 0.12);
}

.dashboard-header h1 {
    color: #FFFFFF !important;
    font-size: 34px;
    margin-bottom: 8px;
}

.dashboard-header p {
    color: #DCE8F8 !important;
    margin-bottom: 0;
}

/* KPI cards */
.metric-card {
    background: #FFFFFF;
    padding: 22px 18px;
    border-radius: 15px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.045);
    min-height: 125px;
    transition: transform 0.2s ease;
}

.metric-card:hover {
    transform: translateY(-3px);
}

.metric-label {
    color: #64748B;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 10px;
}

.metric-value {
    color: #172B4D;
    font-size: 29px;
    font-weight: 750;
}

.metric-icon {
    font-size: 23px;
    margin-bottom: 8px;
}

.section-heading {
    color: #172B4D;
    font-size: 22px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 16px;
}

/* Charts */
div[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    padding: 12px;
    border: 1px solid #E2E8F0;
    border-radius: 15px;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.045);
    margin-bottom: 20px;
}

/* Findings */
.finding-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-left: 4px solid #3B82F6;
    border-radius: 10px;
    padding: 15px 18px;
    margin-bottom: 10px;
    color: #334155;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.035);
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: #E2E8F0;
    padding: 7px;
    border-radius: 12px;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    border-radius: 8px;
    padding: 10px 18px;
}

.stTabs [aria-selected="true"] {
    background: #FFFFFF !important;
    color: #1D4ED8 !important;
}

/* Table */
[data-testid="stDataFrame"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    overflow: hidden;
}

/* Footer */
.dashboard-footer {
    text-align: center;
    padding: 22px;
    color: #64748B;
    font-size: 13px;
    border-top: 1px solid #DCE4EE;
    margin-top: 35px;
}

hr {
    border-color: #DCE4EE !important;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. LOAD DATA
# =====================================================

DATA_PATH = "dataset/cleaned_ai_tool_adoption.csv"


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


try:
    df = load_data()
except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()


required_columns = [
    "AI_Tool",
    "AI_Purpose",
    "AI_Usage_Hours_Per_Day",
    "Monthly_AI_Cost",
    "User_Type",
    "Country",
    "Profession",
    "Would_Recommend"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()


# =====================================================
# 4. DATA CLEANING
# =====================================================

df["AI_Usage_Hours_Per_Day"] = pd.to_numeric(
    df["AI_Usage_Hours_Per_Day"],
    errors="coerce"
)

df["Monthly_AI_Cost"] = pd.to_numeric(
    df["Monthly_AI_Cost"],
    errors="coerce"
)


def standardize_tool(value):

    if pd.isna(value):
        return value

    name = str(value).strip().lower()

    tool_mapping = {
        "chatgpt": "ChatGPT",
        "chat gpt": "ChatGPT",
        "google gemini": "Google Gemini",
        "googlegemini": "Google Gemini",
        "gemini": "Google Gemini",
        "microsoft copilot": "Microsoft Copilot",
        "copilot": "Microsoft Copilot",
        "claude": "Claude",
        "perplexity": "Perplexity AI",
        "perplexity ai": "Perplexity AI",
        "grammarly": "Grammarly",
        "meta ai": "Meta AI",
        "deepseek": "DeepSeek"
    }

    return tool_mapping.get(name, str(value).strip())


df["AI_Tool"] = df["AI_Tool"].apply(standardize_tool)


# =====================================================
# 5. SIDEBAR FILTERS
# =====================================================

st.sidebar.markdown("""
<div style="padding: 12px 0 20px 0;">
    <div style="font-size: 27px; font-weight: 750;">
        🤖 AI INSIGHTS
    </div>
    <div style="font-size: 12px; color: #AFC2DF;">
        ADOPTION & USAGE ANALYTICS
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.subheader("Dashboard Filters")
st.sidebar.caption("Customize your analysis below.")

user_options = sorted(
    df["User_Type"].dropna().unique().tolist()
)

tool_options = sorted(
    df["AI_Tool"].dropna().unique().tolist()
)

country_options = sorted(
    df["Country"].dropna().unique().tolist()
)

selected_users = st.sidebar.multiselect(
    "User Type",
    user_options,
    default=user_options
)

selected_tools = st.sidebar.multiselect(
    "AI Tool",
    tool_options,
    default=tool_options
)

selected_countries = st.sidebar.multiselect(
    "Country",
    country_options,
    default=country_options
)

filtered_df = df[
    df["User_Type"].isin(selected_users)
    & df["AI_Tool"].isin(selected_tools)
    & df["Country"].isin(selected_countries)
].copy()


# =====================================================
# 6. HEADER
# =====================================================

st.markdown("""
<div class="dashboard-header">
    <div style="font-size: 12px; color: #AFC9EA;
                font-weight: 700; letter-spacing: 2px;">
        DATA ANALYTICS PROJECT
    </div>
    <h1>AI Tool Adoption & Usage Analysis</h1>
    <p>
        Exploring AI adoption, usage behaviour, user preferences
        and emerging patterns through interactive data analytics.
    </p>
</div>
""", unsafe_allow_html=True)


if filtered_df.empty:
    st.warning(
        "No records match the selected filters. "
        "Please change your filter selections."
    )
    st.stop()


st.caption(
    f"Showing {len(filtered_df):,} records "
    f"out of {len(df):,} total records."
)


# =====================================================
# 7. KPI CALCULATIONS
# =====================================================

total_users = len(filtered_df)
total_tools = filtered_df["AI_Tool"].nunique()

average_usage = filtered_df[
    "AI_Usage_Hours_Per_Day"
].mean()

recommendations = (
    filtered_df["Would_Recommend"]
    .dropna()
    .astype(str)
    .str.strip()
    .str.lower()
)

valid_recommendations = len(recommendations)

recommend_yes_count = (
    recommendations == "yes"
).sum()

recommend_percentage = (
    recommend_yes_count / valid_recommendations * 100
    if valid_recommendations > 0
    else 0
)


# =====================================================
# 8. KPI CARDS
# =====================================================

st.markdown(
    '<div class="section-heading">Dashboard Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">👥</div>
        <div class="metric-label">TOTAL USERS</div>
        <div class="metric-value">{total_users:,}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">🧠</div>
        <div class="metric-label">AI TOOLS</div>
        <div class="metric-value">{total_tools}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    usage_display = (
        f"{average_usage:.2f} hrs"
        if pd.notna(average_usage)
        else "N/A"
    )

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">⏱️</div>
        <div class="metric-label">AVERAGE DAILY USAGE</div>
        <div class="metric-value">{usage_display}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">👍</div>
        <div class="metric-label">WOULD RECOMMEND</div>
        <div class="metric-value">{recommend_percentage:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)

st.caption(
    "Recommendation percentage = Yes responses divided by "
    "all valid Yes, No, and Maybe responses."
)


# =====================================================
# 9. CHART STYLE
# =====================================================

chart_colors = [
    "#3B82F6",
    "#8B5CF6",
    "#14B8A6",
    "#F59E0B",
    "#EC4899",
    "#06B6D4",
    "#6366F1",
    "#84CC16"
]


def style_chart(fig):

    fig.update_layout(
        template="plotly_white",
        colorway=chart_colors,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",

        font=dict(
            family="Arial",
            color="#334155",
            size=12
        ),

        title_font=dict(
            size=19,
            color="#172B4D"
        ),

        title_x=0.02,

        xaxis=dict(
            title_font=dict(color="#475569"),
            tickfont=dict(color="#64748B"),
            gridcolor="#EDF2F7",
            zerolinecolor="#E2E8F0"
        ),

        yaxis=dict(
            title_font=dict(color="#475569"),
            tickfont=dict(color="#64748B"),
            gridcolor="#EDF2F7",
            zerolinecolor="#E2E8F0"
        ),

        margin=dict(
            l=30,
            r=30,
            t=65,
            b=30
        ),

        legend=dict(
            font=dict(
                color="#334155",
                size=12
            ),
            bgcolor="rgba(255,255,255,0)"
        ),

        hoverlabel=dict(
            bgcolor="#172B4D",
            font_color="white"
        )
    )

    return fig


# =====================================================
# 10. NAVIGATION TABS
# =====================================================

overview_tab, usage_tab, insights_tab = st.tabs([
    "📊 Overview",
    "📈 Usage Analysis",
    "💡 User Insights"
])


# =====================================================
# 11. OVERVIEW TAB
# =====================================================

with overview_tab:

    st.markdown(
        '<div class="section-heading">AI Tool Adoption</div>',
        unsafe_allow_html=True
    )

    tool_counts = (
        filtered_df["AI_Tool"]
        .value_counts()
        .reset_index()
    )

    tool_counts.columns = ["AI Tool", "Users"]

    fig1 = px.bar(
        tool_counts,
        x="AI Tool",
        y="Users",
        color="AI Tool",
        text="Users",
        title="Most Popular AI Tools",
        color_discrete_sequence=chart_colors
    )

    fig1.update_traces(
        textposition="outside",
        marker_line_width=0
    )

    fig1.update_layout(showlegend=False)

    fig1 = style_chart(fig1)

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    st.markdown(
        '<div class="section-heading">Purpose of AI Usage</div>',
        unsafe_allow_html=True
    )

    purpose_counts = (
        filtered_df["AI_Purpose"]
        .value_counts()
        .reset_index()
    )

    purpose_counts.columns = ["Purpose", "Users"]

    fig2 = px.pie(
        purpose_counts,
        names="Purpose",
        values="Users",
        hole=0.52,
        title="Distribution of AI Usage Purposes",
        color_discrete_sequence=chart_colors
    )

    fig2.update_traces(
        textposition="inside",
        textinfo="percent+label",
        textfont_size=13,
        textfont_color="#FFFFFF",
        marker=dict(
            line=dict(color="#FFFFFF", width=2)
        )
    )

    fig2 = style_chart(fig2)

    st.plotly_chart(
        fig2,
        use_container_width=True
    )


# =====================================================
# 12. USAGE ANALYSIS TAB
# =====================================================

with usage_tab:

    st.markdown(
        '<div class="section-heading">Daily Usage Intensity</div>',
        unsafe_allow_html=True
    )

    usage_df = filtered_df.copy()

    usage_df["Usage_Intensity"] = pd.cut(
        usage_df["AI_Usage_Hours_Per_Day"],
        bins=[
            float("-inf"),
            1,
            3,
            float("inf")
        ],
        labels=[
            "Low (Up to 1 hour)",
            "Medium (1–3 hours)",
            "High (Above 3 hours)"
        ]
    )

    intensity_order = [
        "Low (Up to 1 hour)",
        "Medium (1–3 hours)",
        "High (Above 3 hours)"
    ]

    intensity_counts = (
        usage_df["Usage_Intensity"]
        .value_counts()
        .reindex(intensity_order, fill_value=0)
        .reset_index()
    )

    intensity_counts.columns = [
        "Usage Intensity",
        "Users"
    ]

    fig3 = px.bar(
        intensity_counts,
        x="Usage Intensity",
        y="Users",
        color="Usage Intensity",
        text="Users",
        title="AI Usage Intensity Distribution",
        color_discrete_sequence=chart_colors
    )

    fig3.update_traces(
        textposition="outside",
        marker_line_width=0
    )

    fig3.update_layout(showlegend=False)

    fig3 = style_chart(fig3)

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    st.markdown(
        '<div class="section-heading">Monthly AI Cost Analysis</div>',
        unsafe_allow_html=True
    )

    cost_values = filtered_df["Monthly_AI_Cost"]

    cost_category = pd.Series(
        "Unknown",
        index=filtered_df.index,
        dtype="object"
    )

    cost_category.loc[cost_values == 0] = "Zero cost"
    cost_category.loc[cost_values > 0] = "Positive cost"

    cost_counts = (
        cost_category
        .value_counts()
        .reindex(
            ["Zero cost", "Positive cost", "Unknown"],
            fill_value=0
        )
        .reset_index()
    )

    cost_counts.columns = [
        "Monthly AI Cost Category",
        "Users"
    ]

    cost_counts = cost_counts[
        cost_counts["Users"] > 0
    ]

    fig4 = px.pie(
        cost_counts,
        names="Monthly AI Cost Category",
        values="Users",
        hole=0.52,
        title="Monthly AI Cost Distribution (Zero vs Positive)",
        color_discrete_sequence=[
            "#3B82F6",
            "#8B5CF6",
            "#94A3B8"
        ]
    )

    fig4.update_traces(
        textposition="inside",
        textinfo="percent+label",
        textfont_size=13,
        textfont_color="#FFFFFF",
        marker=dict(
            line=dict(color="#FFFFFF", width=2)
        )
    )

    fig4 = style_chart(fig4)

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

    st.caption(
        "Cost categories are based on recorded monthly AI cost. "
        "They do not necessarily indicate actual subscription status."
    )


# =====================================================
# 13. USER INSIGHTS TAB
# =====================================================

with insights_tab:

    st.markdown(
        '<div class="section-heading">AI Tool Preferences by Occupation</div>',
        unsafe_allow_html=True
    )

    top_professions = (
        filtered_df["Profession"]
        .value_counts()
        .head(10)
        .index
    )

    occupation_data = filtered_df[
        filtered_df["Profession"].isin(top_professions)
    ].copy()

    occupation_data = (
        occupation_data
        .groupby(
            ["Profession", "AI_Tool"],
            dropna=False
        )
        .size()
        .reset_index(name="Users")
    )

    fig5 = px.bar(
        occupation_data,
        x="Users",
        y="Profession",
        color="AI_Tool",
        orientation="h",
        barmode="stack",
        title="AI Tool Usage Across Top 10 Professions",
        color_discrete_sequence=chart_colors
    )

    fig5.update_layout(
        yaxis={
            "categoryorder": "total ascending"
        }
    )

    fig5 = style_chart(fig5)

    st.plotly_chart(
        fig5,
        use_container_width=True
    )

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">Key Findings & Insights</div>',
        unsafe_allow_html=True
    )

    popular_tool = filtered_df["AI_Tool"].mode()

    if not popular_tool.empty:

        popular_tool_name = popular_tool.iloc[0]

        popular_tool_count = (
            filtered_df["AI_Tool"] == popular_tool_name
        ).sum()

        st.markdown(
            f"""
            <div class="finding-card">
                <b>🏆 Most Popular AI Tool</b><br>
                {popular_tool_name} is used by
                <b>{popular_tool_count}</b> respondents.
            </div>
            """,
            unsafe_allow_html=True
        )

    popular_purpose = filtered_df["AI_Purpose"].mode()

    if not popular_purpose.empty:

        popular_purpose_name = popular_purpose.iloc[0]

        popular_purpose_count = (
            filtered_df["AI_Purpose"] == popular_purpose_name
        ).sum()

        st.markdown(
            f"""
            <div class="finding-card">
                <b>🎯 Most Common AI Purpose</b><br>
                {popular_purpose_name} is the most common purpose,
                reported by <b>{popular_purpose_count}</b> users.
            </div>
            """,
            unsafe_allow_html=True
        )

    usage_df = filtered_df.copy()

    usage_df["Usage_Intensity"] = pd.cut(
        usage_df["AI_Usage_Hours_Per_Day"],
        bins=[
            float("-inf"),
            1,
            3,
            float("inf")
        ],
        labels=[
            "Low (Up to 1 hour)",
            "Medium (1–3 hours)",
            "High (Above 3 hours)"
        ]
    )

    valid_intensity = usage_df[
        "Usage_Intensity"
    ].dropna()

    if not valid_intensity.empty:

        common_intensity = valid_intensity.mode().iloc[0]

        intensity_count = (
            valid_intensity == common_intensity
        ).sum()

        st.markdown(
            f"""
            <div class="finding-card">
                <b>⏱️ Daily Usage Pattern</b><br>
                {common_intensity} is the most common usage category,
                with <b>{intensity_count}</b> users.
            </div>
            """,
            unsafe_allow_html=True
        )

    usage_by_user = (
        filtered_df
        .groupby("User_Type")["AI_Usage_Hours_Per_Day"]
        .mean()
        .dropna()
    )

    if not usage_by_user.empty:

        usage_text = ", ".join(
            f"{user_type}: {hours:.2f} hours"
            for user_type, hours in usage_by_user.items()
        )

        st.markdown(
            f"""
            <div class="finding-card">
                <b>👥 Usage by User Type</b><br>
                Average daily usage — {usage_text}.
            </div>
            """,
            unsafe_allow_html=True
        )

    if valid_recommendations > 0:

        st.markdown(
            f"""
            <div class="finding-card">
                <b>👍 User Recommendation</b><br>
                <b>{recommend_yes_count}</b> out of
                <b>{valid_recommendations}</b> valid responses
                ({recommend_percentage:.1f}%) said Yes.
            </div>
            """,
            unsafe_allow_html=True
        )


# =====================================================
# 14. COMPLETE DATASET TABLE
# =====================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">🗂️ Complete Dataset Overview</div>',
    unsafe_allow_html=True
)

st.write(
    "Explore the records included in the analysis. "
    "The table updates automatically when dashboard filters change."
)

# Dataset summary
table_col1, table_col2 = st.columns(2)

with table_col1:
    st.metric(
        "Total Records",
        f"{len(filtered_df):,}"
    )

with table_col2:
    st.metric(
        "Total Columns",
        len(filtered_df.columns)
    )

# Search dataset
search_text = st.text_input(
    "🔍 Search Dataset",
    placeholder="Search by tool, country, profession or keyword..."
)

display_df = filtered_df.copy()

if search_text:

    search_mask = display_df.astype(str).apply(
        lambda column: column.str.contains(
            search_text,
            case=False,
            na=False
        )
    ).any(axis=1)

    display_df = display_df[search_mask]

st.caption(
    f"Displaying {len(display_df):,} records."
)

# Full dataset table
st.dataframe(
    display_df,
    use_container_width=True,
    height=450,
    hide_index=True
)

# Download dataset
csv_data = display_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Dataset as CSV",
    data=csv_data,
    file_name="AI_Tool_Adoption_Analysis.csv",
    mime="text/csv",
    use_container_width=True
)


# =====================================================
# 15. FOOTER
# =====================================================

st.markdown("""
<div class="dashboard-footer">
    <b>AI Tool Adoption & Usage Analysis</b><br>
    Interactive Data Analytics Dashboard
    <br><br>
    Built with Python | Pandas | Streamlit | Plotly
</div>
""", unsafe_allow_html=True)

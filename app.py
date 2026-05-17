import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="AI Adoption & ROI Dashboard", page_icon="🚀", layout="wide", initial_sidebar_state="expanded")

# --- CUSTOM CSS FOR AESTHETICS ---
st.markdown("""
    <style>
    /* Main background */
    .stApp {
        background-color: #0E1117;
        color: #FAFAFA;
    }
    /* Metric Cards */
    div[data-testid="metric-container"] {
        background-color: #1E2329;
        border: 1px solid #2B3139;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    /* Headers */
    h1, h2, h3 {
        color: #00D2FF;
        font-family: 'Inter', sans-serif;
    }
    </style>
""", unsafe_allow_html=True)

# --- LOAD DATA ---
@st.cache_data
def load_data():
    try:
        df = pd.read_csv('ai_adoption_data.csv')
        return df
    except FileNotFoundError:
        st.error("Data file not found. Please run generate_data.py first.")
        return pd.DataFrame()

df = load_data()

if df.empty:
    st.stop()

# --- SIDEBAR FILTERS ---
st.sidebar.header("Filter Data")
st.sidebar.markdown("Use these filters to slice the dashboard data.")

# Month Filter
all_months = sorted(df['Month'].unique())
selected_month = st.sidebar.multiselect("Select Month(s)", all_months, default=all_months)

# Department Filter
all_depts = sorted(df['Department'].unique())
selected_dept = st.sidebar.multiselect("Select Department(s)", all_depts, default=all_depts)

# Tool Filter
all_tools = sorted(df['AITool'].unique())
selected_tool = st.sidebar.multiselect("Select AI Tool(s)", all_tools, default=all_tools)

# Apply Filters
filtered_df = df[
    (df['Month'].isin(selected_month)) &
    (df['Department'].isin(selected_dept)) &
    (df['AITool'].isin(selected_tool))
]

# --- MAIN DASHBOARD HEADER ---
st.title("🚀 Enterprise AI Adoption & ROI Dashboard")
st.markdown("Monitor internal AI tool utilization, analyze cost-efficiency, and track overall business impact.")
st.markdown("---")

# --- KPI METRICS ---
total_licenses = len(filtered_df)
active_users = len(filtered_df[filtered_df['LicenseStatus'] == 'Active'])
utilization_rate = (active_users / total_licenses) * 100 if total_licenses > 0 else 0

total_cost = filtered_df['MonthlyLicenseCost'].sum()
total_hours_saved = filtered_df['EstimatedHoursSaved'].sum()

# Assume an average hourly wage of $50 for ROI calculation
estimated_financial_value = total_hours_saved * 50

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label="Total Provisioned Licenses", value=f"{total_licenses:,}")
with col2:
    st.metric(label="Active Utilization Rate", value=f"{utilization_rate:.1f}%")
with col3:
    st.metric(label="Total Hours Saved", value=f"{total_hours_saved:,.1f} hrs")
with col4:
    st.metric(label="Total License Cost", value=f"${total_cost:,.2f}")

st.markdown("<br>", unsafe_allow_html=True)

# --- VISUALIZATIONS ---

col_left, col_right = st.columns(2)

with col_left:
    # 1. Active Users vs Provisioned by Department
    st.subheader("Adoption by Department")
    dept_adoption = filtered_df.groupby(['Department', 'LicenseStatus']).size().reset_index(name='Count')
    
    fig_adoption = px.bar(
        dept_adoption, 
        x="Department", 
        y="Count", 
        color="LicenseStatus",
        barmode="group",
        color_discrete_map={"Active": "#00D2FF", "Provisioned (Inactive)": "#FF4B4B", "Suspended": "#FFA500"},
        template="plotly_dark"
    )
    fig_adoption.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_adoption, use_container_width=True)

with col_right:
    # 2. Estimated Hours Saved by AI Tool
    st.subheader("Efficiency Impact by Tool")
    tool_efficiency = filtered_df.groupby('AITool')['EstimatedHoursSaved'].sum().reset_index()
    
    fig_efficiency = px.pie(
        tool_efficiency, 
        names='AITool', 
        values='EstimatedHoursSaved',
        hole=0.4,
        color_discrete_sequence=["#3A0CA3", "#4361EE", "#4CC9F0"],
        template="plotly_dark"
    )
    fig_efficiency.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_efficiency, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

col_bottom_left, col_bottom_right = st.columns(2)

with col_bottom_left:
    # 3. Cost Analysis: Spend by Department
    st.subheader("License Spend by Department")
    dept_cost = filtered_df.groupby('Department')['MonthlyLicenseCost'].sum().reset_index()
    
    fig_cost = px.bar(
        dept_cost, 
        x='MonthlyLicenseCost', 
        y='Department', 
        orientation='h',
        color='MonthlyLicenseCost',
        color_continuous_scale="blues",
        template="plotly_dark"
    )
    fig_cost.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", coloraxis_showscale=False)
    st.plotly_chart(fig_cost, use_container_width=True)

with col_bottom_right:
    # 4. Trend: Hours saved over months
    st.subheader("Time Savings Trend")
    trend_data = filtered_df.groupby('Month')['EstimatedHoursSaved'].sum().reset_index()
    
    fig_trend = px.line(
        trend_data, 
        x='Month', 
        y='EstimatedHoursSaved', 
        markers=True,
        line_shape='spline',
        template="plotly_dark"
    )
    fig_trend.update_traces(line_color="#00D2FF", line_width=3, marker=dict(size=8))
    fig_trend.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_trend, use_container_width=True)

# --- RAW DATA EXPANDER ---
with st.expander("View Raw Data"):
    st.dataframe(filtered_df, use_container_width=True)

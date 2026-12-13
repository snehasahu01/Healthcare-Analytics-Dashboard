# ?variant="standard" title="Healthcare Analytics Dashboard — app.py" id="58321"}
import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Healthcare Analytics Dashboard",
    page_icon="🏥",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #17365D;
}
.metric-card {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
</style>
""", unsafe_allow_html=True)


# Load Dataset
@st.cache_data
def load_data():
    df = pd.read_csv("healthcare_cleaned.csv")

    df["Date of Admission"] = pd.to_datetime(
        df["Date of Admission"], errors="coerce"
    )

    df["Discharge Date"] = pd.to_datetime(
        df["Discharge Date"], errors="coerce"
    )

    df["Billing Amount"] = pd.to_numeric(
        df["Billing Amount"], errors="coerce"
    )

    df["Length of Stay"] = pd.to_numeric(
        df["Length of Stay"], errors="coerce"
    )

    return df


df = load_data()


# Dashboard Header
st.title("🏥 Healthcare Operations & Patient Insights")
st.markdown(
    "An interactive dashboard for analyzing patient demographics, "
    "hospital performance, admissions and medical trends."
)

st.markdown("---")


# Sidebar Filters
st.sidebar.title("🔍 Dashboard Filters")

gender_options = ["All"] + sorted(df["Gender"].dropna().unique().tolist())

condition_options = ["All"] + sorted(
    df["Medical Condition"].dropna().unique().tolist()
)

admission_options = ["All"] + sorted(
    df["Admission Type"].dropna().unique().tolist()
)

gender = st.sidebar.selectbox("Select Gender", gender_options)
condition = st.sidebar.selectbox("Medical Condition", condition_options)
admission = st.sidebar.selectbox("Admission Type", admission_options)

min_date = df["Date of Admission"].min().date()
max_date = df["Date of Admission"].max().date()

date_range = st.sidebar.date_input(
    "Admission Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)


# Apply Filters
filtered_df = df.copy()

if gender != "All":
    filtered_df = filtered_df[filtered_df["Gender"] == gender]

if condition != "All":
    filtered_df = filtered_df[
        filtered_df["Medical Condition"] == condition
    ]

if admission != "All":
    filtered_df = filtered_df[
        filtered_df["Admission Type"] == admission
    ]

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range

    filtered_df = filtered_df[
        filtered_df["Date of Admission"].dt.date.between(
            start_date, end_date
        )
    ]


# KPI Section
st.subheader("📊 Healthcare Overview")

col1, col2, col3, col4 = st.columns(4)

total_patients = len(filtered_df)

average_billing = filtered_df["Billing Amount"].mean()

average_stay = filtered_df["Length of Stay"].mean()

total_hospitals = filtered_df["Hospital"].nunique()

col1.metric("Total Patients", f"{total_patients:,}")

col2.metric(
    "Average Billing",
    f"${average_billing:,.2f}" if pd.notna(average_billing) else "N/A"
)

col3.metric(
    "Average Stay",
    f"{average_stay:.1f} Days" if pd.notna(average_stay) else "N/A"
)

col4.metric("Total Hospitals", f"{total_hospitals:,}")

st.markdown("---")


# Patient Demographics
st.subheader("👥 Patient Demographics")

col1, col2 = st.columns(2)

with col1:
    gender_data = filtered_df["Gender"].value_counts().reset_index()
    gender_data.columns = ["Gender", "Patients"]

    fig = px.pie(
        gender_data,
        names="Gender",
        values="Patients",
        hole=0.45,
        title="Patient Distribution by Gender"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    age_data = filtered_df.dropna(subset=["Age"])

    fig = px.histogram(
        age_data,
        x="Age",
        nbins=20,
        title="Patient Age Distribution",
        color_discrete_sequence=["#3498DB"]
    )

    st.plotly_chart(fig, use_container_width=True)


# Medical Analysis
st.markdown("---")
st.subheader("🩺 Medical Condition Analysis")

col1, col2 = st.columns(2)

with col1:
    condition_data = (
        filtered_df["Medical Condition"]
        .value_counts()
        .reset_index()
    )

    condition_data.columns = ["Medical Condition", "Patients"]

    fig = px.bar(
        condition_data,
        x="Medical Condition",
        y="Patients",
        title="Patients by Medical Condition",
        color="Patients",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    medication_data = (
        filtered_df["Medication"]
        .value_counts()
        .reset_index()
    )

    medication_data.columns = ["Medication", "Patients"]

    fig = px.pie(
        medication_data,
        names="Medication",
        values="Patients",
        title="Medication Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)


# Hospital Performance
st.markdown("---")
st.subheader("🏨 Hospital Performance")

hospital_data = (
    filtered_df.groupby("Hospital")
    .agg(
        Total_Patients=("Hospital", "size"),
        Average_Billing=("Billing Amount", "mean")
    )
    .reset_index()
    .sort_values("Total_Patients", ascending=False)
    .head(10)
)

fig = px.bar(
    hospital_data,
    x="Hospital",
    y="Total_Patients",
    title="Top 10 Hospitals by Patient Admissions",
    color="Total_Patients",
    color_continuous_scale="Teal"
)

st.plotly_chart(fig, use_container_width=True)


# Admission Trends
st.markdown("---")
st.subheader("📈 Monthly Admission Trends")

monthly_data = filtered_df.dropna(
    subset=["Date of Admission"]
).copy()

monthly_data["Month"] = (
    monthly_data["Date of Admission"].dt.to_period("M").astype(str)
)

monthly_data = (
    monthly_data.groupby("Month")
    .size()
    .reset_index(name="Total Admissions")
)

fig = px.line(
    monthly_data,
    x="Month",
    y="Total Admissions",
    markers=True,
    title="Monthly Patient Admissions"
)

st.plotly_chart(fig, use_container_width=True)


# Admission Type and Test Results
st.markdown("---")
st.subheader("📋 Admission & Test Results Analysis")

col1, col2 = st.columns(2)

with col1:
    admission_data = (
        filtered_df["Admission Type"]
        .value_counts()
        .reset_index()
    )

    admission_data.columns = ["Admission Type", "Patients"]

    fig = px.pie(
        admission_data,
        names="Admission Type",
        values="Patients",
        title="Admission Type Distribution",
        hole=0.4
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    test_data = (
        filtered_df["Test Results"]
        .value_counts()
        .reset_index()
    )

    test_data.columns = ["Test Results", "Patients"]

    fig = px.bar(
        test_data,
        x="Test Results",
        y="Patients",
        title="Test Results Distribution",
        color="Patients"
    )

    st.plotly_chart(fig, use_container_width=True)


# Raw Data
st.markdown("---")
st.subheader("📁 Healthcare Records")

st.dataframe(
    filtered_df.drop(columns=["Name"], errors="ignore"),
    use_container_width=True,
    height=350
)

# Download Filtered Data
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Data",
    data=csv,
    file_name="healthcare_filtered_data.csv",
    mime="text/csv"
)

# Footer
st.markdown("---")

st.markdown(
    "<center>Healthcare Operations & Patient Insights Dashboard | "
    "Developed by Sneha Sahu</center>",
    unsafe_allow_html=True
)
# 🏥 Healthcare Analytics Dashboard | Power BI, Python & MySQL

## 1. Project Title / Headline

**Healthcare Analytics: Interactive Hospital & Patient Insights Dashboard**

A comprehensive data analytics project built to analyze hospital admissions, patient demographics, medical conditions, treatment patterns, billing amounts, insurance providers, and hospital performance using Python, MySQL, and Power BI.

## 2. Short Description / Purpose

The Healthcare Analytics Dashboard is an interactive business intelligence solution designed to explore and analyze healthcare data.

The project focuses on understanding patient admission trends, hospital performance, medical conditions, patient demographics, treatment patterns, length of hospital stays, and billing information.

It transforms raw healthcare data into meaningful insights that can help healthcare organizations improve operational efficiency, monitor hospital performance, and make data-driven decisions.

## 3. Tech Stack

The project was developed using the following tools and technologies:

- 🐍 **Python** – Used for data cleaning, preprocessing, and transformation.
- 🗄️ **MySQL** – Used for storing and managing structured healthcare data.
- 📊 **Power BI Desktop** – Used to create interactive dashboards and visual reports.
- 🔄 **Power Query** – Used for data transformation and preparation.
- 🧠 **DAX** – Used to create calculated measures and KPIs.
- 📈 **Data Visualization** – Used charts, KPI cards, bar charts, line charts, and other visuals to communicate insights.
- 📁 **GitHub** – Used for project version control and documentation.

## 4. Data Source

**Dataset: Healthcare Hospital Records**

The dataset contains 55,500 patient records with information about hospital admissions and healthcare services.

Important dataset attributes include:

- Patient Name
- Age
- Gender
- Blood Type
- Medical Condition
- Date of Admission
- Doctor
- Hospital
- Insurance Provider
- Billing Amount
- Room Number
- Admission Type
- Discharge Date
- Medication
- Test Results
- Length of Stay (calculated feature)

**Data Cleaning & Preparation**

The raw healthcare dataset was processed using Python.

The cleaning process included:

- Handling missing values.
- Checking invalid age values.
- Validating admission and discharge dates.
- Identifying invalid hospital stays.
- Calculating Length of Stay.
- Preparing the cleaned dataset for MySQL and Power BI analysis.

The cleaned dataset contains 55,500 records and 16 columns.

## 5. Features / Highlights

### 🔹 Business Problem

Healthcare organizations generate large amounts of patient and hospital data every day.

Analyzing this information manually makes it difficult to identify admission patterns, understand patient demographics, monitor hospital performance, and evaluate healthcare costs.

Important business questions include:

- Which medical conditions are most common among patients?
- Which age groups have the highest hospital admissions?
- What is the distribution of patients by gender?
- Which hospitals handle the highest number of admissions?
- Which insurance providers cover the most patients?
- What is the average length of hospital stay?
- How do admission types vary across patients?
- Which medical conditions contribute to higher billing amounts?

The dashboard aims to transform raw healthcare records into meaningful and actionable business insights.

### 🎯 Goal of the Dashboard

The main objective is to develop an interactive healthcare analytics solution that:

- Monitors overall patient admission trends.
- Analyzes patient demographics.
- Identifies frequently occurring medical conditions.
- Compares hospital performance.
- Evaluates billing and healthcare costs.
- Analyzes insurance provider distribution.
- Tracks patient length of stay.
- Supports data-driven healthcare decisions.

### 📊 Walkthrough of Key Analytics

**🔹 Patient Admission Analysis**

Analyzes the number of patient admissions over time to identify admission trends and patterns.

**🔹 Medical Condition Analysis**

Examines the distribution of different medical conditions to understand which conditions are most frequently reported.

**🔹 Patient Demographics**

Provides insights into patient age groups, gender distribution, and blood type distribution.

**🔹 Hospital Performance**

Helps compare hospitals based on patient admissions and healthcare-related metrics.

**🔹 Insurance Provider Analysis**

Examines the distribution of patients across different insurance providers.

**🔹 Admission Type Analysis**

Compares Emergency, Urgent, and Elective admissions to understand hospital admission patterns.

**🔹 Billing Analysis**

Analyzes billing amounts across medical conditions, hospitals, and insurance providers.

**🔹 Length of Stay Analysis**

Uses the calculated Length of Stay feature to understand how long patients remain hospitalized.

### 🔹 Interactive Dashboard

The Power BI dashboard enables users to explore healthcare data through interactive filters and visualizations.

Users can perform focused analysis by selecting relevant categories and filtering the available data.

## 💡 Business Impact & Insights

**Hospital Performance:** Identify admission patterns and compare hospital-level performance.

**Patient Analysis:** Understand patient demographics and medical condition distribution.

**Healthcare Cost Analysis:** Evaluate billing patterns and identify cost-related trends.

**Resource Planning:** Use admission and length-of-stay information to support hospital resource planning.

**Insurance Analysis:** Understand insurance provider distribution and coverage patterns.

**Data-Driven Decisions:** Convert raw healthcare records into meaningful insights that can support better healthcare management.

## 6. Screenshots / Demos

### 📸 Dashboard Preview

GitHub : https://github.com/snehasahu01/Healthcare-Analytics-Dashboard/blob/main/PowerBI/dashboard_preview.png
`![Healthcare Analytics Dashboard](PowerBI/dashboard_preview.png)`

### 📁 Project Files

- `app.py` – Application file.
- `clean_data.py` – Python data cleaning script.
- `healthcare_dataset.csv` – Original dataset.
- `healthcare_cleaned.csv` – Processed healthcare dataset.
- `PowerBI/` – Power BI dashboard files.
- `requirements.txt` – Python dependencies.

## 7. Project Outcome

This project demonstrates an end-to-end data analytics workflow, starting from raw healthcare data and progressing through Python-based data cleaning, MySQL data management, and interactive Power BI visualization.

It showcases practical skills in data preprocessing, SQL, data analysis, dashboard development, and business intelligence.

---

**Developed by: Sneha Sahu**

**Domain:** Data Analytics | Healthcare Analytics

**Tools:** Python | MySQL | Power BI | DAX | GitHub

# AI Tool Adoption & Usage Analysis

## Project Overview

AI Tool Adoption & Usage Analysis is an interactive data analytics project developed using Python and Streamlit.

The project explores how individuals use different Artificial Intelligence tools, their purposes of usage, daily usage patterns, monthly AI costs, and willingness to recommend AI tools.

The dashboard provides interactive filters and visualisations to explore the dataset and understand AI adoption trends.

## Objectives

- Analyse the adoption of different AI tools.
- Identify the most commonly used AI tools.
- Understand the purposes of AI usage.
- Analyse daily AI usage patterns.
- Explore monthly AI costs.
- Compare AI tool preferences across professions.
- Examine users' willingness to recommend AI tools.

## Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- VS Code

## Dataset Information

- Total records: 288
- Total columns: 19
- Dataset format: CSV
- Dataset file: `cleaned_ai_tool_adoption.csv`

## Dashboard Features

1. Interactive filters for User Type, AI Tool, and Country.
2. KPI cards displaying important statistics.
3. AI Tool Adoption Analysis.
4. Purpose of AI Usage.
5. Daily Usage Intensity.
6. Monthly AI Cost Analysis.
7. AI Tool Preferences by Occupation.
8. Dynamic Key Findings.
9. Filtered Dataset Explorer.

## Project Structure

```text
AI Tool Adoption and Usage Analysis/
│
├── app.py
├── README.md
├── requirements.txt
│
├── dataset/
│   └── cleaned_ai_tool_adoption.csv
│
├── notebooks/
│
└── visualizations/
```

## Installation and Execution

### 1. Clone or download the project

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit application

```bash
streamlit run app.py
```

### 4. Open the dashboard

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## Key Findings

The dataset contains 288 records.

- ChatGPT is the most popular AI tool, with 129 users.
- Coding is the most common AI usage purpose, with 78 users.
- Medium daily usage intensity is the most common category.
- 175 respondents said they would recommend AI tools.

## Conclusion

This project demonstrates how data analytics and interactive visualisation can be used to understand AI tool adoption and usage behaviour.

The dashboard enables users to explore patterns, compare categories, and gain insights through interactive data filtering.

---

**Project:** AI Tool Adoption & Usage Analysis  
**Developed using:** Python, Pandas, Streamlit and Plotly

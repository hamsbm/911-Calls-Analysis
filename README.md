# 911-Calls-Analysis
Exploratory data analysis of 911 emergency calls using Python, Pandas, Matplotlib, and Seaborn.
# 911 Emergency Calls Analysis

## Project Overview

This project focuses on analyzing 911 emergency call data using Python to identify patterns, trends, and the most common reasons for emergency calls.

Exploratory Data Analysis (EDA) and data visualization techniques are used to understand the distribution of emergency calls across different locations, hours, days, and months. The analysis provides insights into emergency call patterns and can support data-driven decision-making and emergency resource planning.

## Project Objectives

- Identify the most common reasons for emergency calls.
- Analyze the geographical distribution of emergency calls.
- Identify the top five ZIP codes and townships by call volume.
- Explore hourly, daily, and monthly call patterns.
- Compare different emergency categories.
- Visualize relationships and patterns using heatmaps and cluster maps.

## Dataset

The dataset contains information about 911 emergency calls, including:

- Latitude and longitude.
- ZIP code.
- Township.
- Emergency call title.
- Timestamp.

Emergency calls are classified into three main categories:

- **EMS:** Emergency Medical Services.
- **Fire:** Fire-related emergencies.
- **Traffic:** Traffic-related incidents.

## Project Methodology

### 1. Data Exploration
- Inspecting the dataset structure and data types.
- Identifying unique emergency call types.
- Analyzing the frequency of emergency calls across different locations.

### 2. Data Preprocessing and Feature Engineering
- Converting timestamps into datetime format.
- Extracting emergency categories from call titles.
- Creating new features: Hour, Month, Day of Week, and Date.
- Converting numerical weekdays into readable day names.

### 3. Exploratory Data Analysis (EDA)
- Emergency call frequency analysis.
- Geographical distribution analysis.
- Temporal pattern analysis.
- Emergency category comparison.
- Monthly trend analysis using linear regression visualization.

### 4. Data Visualization
- Count plots.
- Line charts.
- Linear regression plots.
- Heatmaps.
- Hierarchical cluster maps.

## Technologies and Libraries

| Technology | Purpose |
|---|---|
| Python | Programming and data analysis |
| Pandas | Data manipulation, aggregation, and preprocessing |
| NumPy | Numerical computing library |
| Matplotlib | Data visualization and chart customization |
| Seaborn | Statistical visualization, heatmaps, and cluster maps |

## Skills Demonstrated

- Data Analysis
- Exploratory Data Analysis (EDA)
- Data Preprocessing
- Feature Engineering
- Data Aggregation
- Statistical Visualization
- Time-Series Exploratory Analysis
- Pattern Recognition
- Python Programming

## Project Outcome

The project demonstrates how raw emergency call data can be transformed into meaningful visual insights. The analysis helps identify emergency call patterns, compare incident categories, and explore how emergency demand varies across locations and time periods.

These insights can support emergency service planning and resource allocation.

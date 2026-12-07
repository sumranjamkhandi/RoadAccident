# 🚦 Smart City Traffic and Road Safety Analytics System

### An Integrated Data Analytics Platform for Urban Traffic Monitoring and Road Safety Analysis

![Python](https://img.shields.io/badge/Python-3.x-blue)
![MySQL](https://img.shields.io/badge/Database-MySQL-blue)
![Power BI](https://img.shields.io/badge/Visualization-Power%20BI-yellow)
![Streamlit](https://img.shields.io/badge/Web%20Application-Streamlit-red)
![Status](https://img.shields.io/badge/Project-Academic%20Analytics-purple)

---

## 1. Project Overview

The **Smart City Traffic and Road Safety Analytics System** is an integrated data analytics project developed to analyse urban traffic patterns, road accidents, road infrastructure conditions, traffic violations and weather-related road conditions.

Increasing vehicle usage, urban development, traffic congestion and road infrastructure challenges create significant concerns for road safety. Traffic-related information is generally maintained across different datasets, making it difficult to analyse multiple factors together.

This project combines data from five different datasets and applies data analytics techniques to transform raw records into meaningful information.

The system uses Microsoft Excel and Python for data preparation and analysis, MySQL for database management, Power BI for interactive dashboards and Streamlit for developing a web-based analytics application.

The application provides analytical views of traffic and accident information, interactive filtering, CSV dataset uploading, statistical visualizations and a Linear Regression module for examining the relationship between traffic speed and accident risk scores.

**Project Domain:** Data Analytics

**Project Type:** Academic Major Project

**Geographical Focus:** Indian Cities and Urban Road Networks

**Total Datasets:** 5

**Total Dataset Records:** 10,000 (2,000 records per dataset)

---

## 2. Problem Statement

Traffic congestion and road accidents are major challenges faced by rapidly developing urban areas.

The availability of traffic, accident, infrastructure, violation and weather information in separate datasets makes it difficult to understand the overall road safety situation.

Raw datasets may also contain missing values, inconsistent data types, duplicate records and formatting issues, which affect the quality of analysis.

There is a need for an integrated analytical system that can collect, clean, process, store and analyse different traffic-related datasets.

The proposed system aims to identify accident patterns, traffic congestion levels, infrastructure conditions, violation trends and environmental factors associated with road safety through interactive dashboards and analytical techniques.

---

## 3. Project Objectives

The major objectives of this project are:

1. To collect and organize traffic-related datasets representing Indian cities.
2. To analyse road accident patterns and accident severity.
3. To identify traffic congestion patterns and peak traffic periods.
4. To examine road infrastructure conditions and maintenance requirements.
5. To analyse traffic violation categories and payment status.
6. To study weather conditions, visibility and road surface conditions.
7. To perform data cleaning and preprocessing using Python and Excel.
8. To conduct Exploratory Data Analysis (EDA) using statistical methods and visualizations.
9. To store structured datasets in a MySQL database.
10. To develop interactive dashboards using Power BI.
11. To build a web-based analytics application using Streamlit.
12. To implement dynamic year-wise and city-wise filtering.
13. To examine the relationship between traffic speed and accident risk using Linear Regression.

---

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing, analysis and application development |
| Pandas | Dataset loading, cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Statistical visualizations |
| Seaborn | Exploratory data analysis |
| Plotly | Interactive charts and graphs |
| Microsoft Excel | Initial inspection, cleaning and PivotTables |
| MySQL | Structured database storage and SQL analysis |
| MySQL Workbench | Database management |
| Power BI | Interactive analytical dashboards |
| Streamlit | Web-based analytics application |
| Scikit-learn | Linear Regression and model evaluation |
| VS Code | Development environment |
| Git and GitHub | Source code management and project sharing |

---

## 5. Dataset Description

The project uses five separate datasets, each containing 2,000 records.

All datasets are designed around Indian city road networks and share common geographical identifiers such as `Road_ID`, `City` and `State`.

### 5.1 City Traffic Flow Dataset

**File:** `city_traffic_flow.csv`

**Records:** 2,000

**Purpose:** To analyse traffic volume, average vehicle speed, road occupancy, congestion levels and peak traffic periods.

**Important columns:**

- Observation_ID
- Observation_Date
- Observation_Time
- Road_ID
- Road_Name
- State
- City
- Road_Type
- Vehicle_Count
- Average_Speed_KMH
- Road_Occupancy_Percentage
- Road_Capacity_Vehicles
- Congestion_Level
- Peak_Period
- Weather_Category

**Analysis performed:**

- City-wise traffic volume analysis.
- Average vehicle speed analysis.
- Traffic congestion distribution.
- Peak-period traffic analysis.
- Road occupancy and capacity analysis.

### 5.2 Road Accidents Dataset

**File:** `road_accidents.csv`

**Records:** 2,000

**Purpose:** To examine accident frequency, accident severity, vehicle involvement, casualties and accident risk scores.

**Important columns:**

- Accident_ID
- Accident_Date
- Accident_Time
- Road_ID
- Road_Name
- State
- City
- Road_Type
- Accident_Type
- Vehicle_Type
- Number_of_Vehicles
- Number_of_Casualties
- Number_of_Fatalities
- Weather_Condition
- Road_Surface
- Lighting_Condition
- Estimated_Speed_KMH
- Accident_Severity
- Accident_Cause_Category
- Accident_Risk_Score

**Analysis performed:**

- Accident severity distribution.
- Accident type analysis.
- Vehicle-wise accident analysis.
- City-wise accident frequency.
- Accident risk score analysis.
- Geographical accident hotspot analysis.

### 5.3 Road Infrastructure Dataset

**File:** `road_infrastructure.csv`

**Records:** 2,000

**Purpose:** To analyse road infrastructure assets, road conditions, maintenance status and infrastructure-related issues.

**Important columns:**

- Asset_ID
- Road_ID
- Road_Name
- State
- City
- Road_Type
- Asset_Type
- Road_Length_KM
- Lane_Count
- Surface_Type
- Condition_Score
- Condition_Category
- Maintenance_Status
- Inspection_Date
- Traffic_Load_Category
- Asset_Age_Years
- Maintenance_Priority
- Pothole_Count
- Streetlight_Availability_Percentage

**Analysis performed:**

- Road condition analysis.
- Infrastructure asset distribution.
- Pothole analysis.
- Maintenance priority analysis.
- City-wise infrastructure comparison.
- Road surface condition analysis.

### 5.4 Traffic Violations Dataset

**File:** `traffic_violations.csv`

**Records:** 2,000

**Purpose:** To examine traffic violations, violation categories, detection methods and fine payment status.

**Important columns:**

- Violation_ID
- Violation_Date
- Violation_Time
- Road_ID
- Road_Name
- State
- City
- Road_Type
- Vehicle_Type
- Violation_Type
- Detection_Method
- Fine_Amount_INR
- Payment_Status
- Peak_Period

**Analysis performed:**

- Violation type distribution.
- Vehicle-wise violation analysis.
- City-wise violation patterns.
- Detection method analysis.
- Paid, unpaid and pending fine analysis.
- Peak-period violation analysis.

### 5.5 Weather and Road Conditions Dataset

**File:** `weather_road_conditions.csv`

**Records:** 2,000

**Purpose:** To analyse environmental and road conditions associated with road safety.

**Important columns:**

- Environment_Record_ID
- Observation_Date
- Road_ID
- Road_Name
- State
- City
- Road_Type
- Weather_Condition
- Visibility_KM
- Lighting_Condition
- Road_Surface_Condition
- Pedestrian_Activity
- Roadside_Obstruction
- Streetlight_Availability_Percentage
- Road_Safety_Risk_Score
- Risk_Category

**Analysis performed:**

- Weather condition analysis.
- Visibility analysis.
- Lighting condition analysis.
- Road surface condition analysis.
- Pedestrian activity analysis.
- Road safety risk category analysis.

### Dataset Summary

| Dataset | Records | Main Analysis |
|---|---:|---|
| City Traffic Flow | 2,000 | Traffic congestion |
| Road Accidents | 2,000 | Accident severity |
| Road Infrastructure | 2,000 | Road conditions |
| Traffic Violations | 2,000 | Violation patterns |
| Weather and Road Conditions | 2,000 | Environmental risk |
| **Total** | **10,000** | **Integrated analysis** |

**Dataset note:** The five project datasets are synthetic academic datasets. They are used to demonstrate data analytics, dashboard development and analytical workflows. They should not be interpreted as official accident statistics or verified real-world traffic measurements.

---

## 6. System Architecture Diagram

The system architecture explains how the five datasets move through the different analytical tools and how the final outputs are generated.

```mermaid
flowchart LR
    A["Five CSV Datasets"] --> B["Microsoft Excel"]
    B --> C["Python Data Processing"]
    C --> D["MySQL Database"]
    D --> E["SQL Analysis"]
    E --> F["Power BI Dashboard"]
    E --> G["Streamlit Application"]

    C --> H["EDA and Visualizations"]
    H --> F
    H --> G
```

### Architecture Explanation

**Data Sources:** Five datasets containing traffic, accidents, infrastructure, violations and weather information.

**Excel:** Initial dataset inspection, data validation, cleaning and spreadsheet analysis.

**Python:** Data preprocessing, missing-value handling, data transformation, EDA and statistical analysis.

**MySQL:** Structured data storage and SQL-based analysis.

**Power BI:** Interactive dashboards, KPI cards, charts and analytical reports.

**Streamlit:** Web-based analytics application with navigation, filters, CSV upload, charts and risk analysis.

---

## 7. Research Methodology

The project follows a structured data analytics methodology.

### Step 1: Data Collection

Five traffic-related datasets were prepared, each containing 2,000 records.

### Step 2: Data Inspection

The datasets were inspected using Python and Pandas.

The following checks were performed:

- Dataset shape.
- Column names.
- Data types.
- Missing values.
- Duplicate records.
- Unique values.
- Date formats.

### Step 3: Data Cleaning

Data cleaning was performed using Excel and Python.

The preprocessing activities included:

- Identifying missing values.
- Checking duplicate records.
- Converting date columns into datetime format.
- Handling missing categorical values.
- Validating numerical columns.
- Saving cleaned datasets separately.

One identified cleaning operation was replacing missing values in `Roadside_Obstruction` with `Unknown`, since it is a categorical field.

### Step 4: Exploratory Data Analysis

EDA was performed to understand the distributions, relationships and patterns within the datasets.

The analysis included:

- Univariate analysis.
- Bivariate analysis.
- Multivariate analysis.
- Descriptive statistics.
- Correlation analysis.
- Graphical visualization.

### Step 5: Database Management

The cleaned datasets were organized into MySQL tables.

SQL queries were used to retrieve and analyse information such as:

- Total accident records.
- Accidents by city.
- Accidents by severity.
- Traffic congestion levels.
- Road infrastructure conditions.
- Traffic violation categories.
- Fine payment status.
- Road safety risk categories.

### Step 6: Dashboard Development

Power BI was used to create interactive dashboards containing KPI cards, charts and slicers.

### Step 7: Web Application Development

Streamlit and Plotly were used to develop the interactive analytics application.

### Step 8: Model Analysis

Linear Regression was applied to examine the relationship between traffic speed and accident risk scores.

### Research Methodology Flowchart

```mermaid
flowchart TD
    A([Start]) --> B["Problem Identification"]
    B --> C["Project Objectives"]
    C --> D["Five Dataset Preparation"]
    D --> E["Initial Data Inspection"]
    E --> F["Data Cleaning and Preprocessing"]
    F --> G["Exploratory Data Analysis"]
    G --> H["MySQL Database Storage"]
    H --> I["SQL Query Analysis"]
    I --> J["Power BI Dashboard"]
    J --> K["Streamlit Application"]
    K --> L["Linear Regression Analysis"]
    L --> M["Results and Interpretation"]
    M --> N([Conclusion])
```

---

## 8. Data Cleaning and Preprocessing

Python Pandas was used to inspect and preprocess the datasets.

The major preprocessing operations included:

| Operation | Description |
|---|---|
| Missing value inspection | Identifying blank or null values |
| Duplicate checking | Detecting repeated complete records |
| Date conversion | Converting date columns into datetime format |
| Data type validation | Checking numerical and categorical columns |
| Missing value handling | Replacing selected categorical missing values with Unknown |
| Cleaned file generation | Saving processed datasets separately |

### Example: Missing Value Handling

```python
df5['Roadside_Obstruction'] = df5['Roadside_Obstruction'].fillna('Unknown')
```

This operation replaces missing categorical values with `Unknown` without deleting the corresponding records.

### Example: Date Conversion

```python
df1['Accident_Date'] = pd.to_datetime(
    df1['Accident_Date'],
    errors='coerce'
)
```

Date conversion supports year-wise, month-wise and time-based analysis.

The original datasets are retained separately from the cleaned datasets.

---

## 9. Exploratory Data Analysis (EDA)

EDA is used to understand the structure and characteristics of the datasets before developing dashboards and analytical models.

### 9.1 Univariate Analysis

Univariate analysis examines one variable at a time.

Examples:

- Accident severity distribution.
- Vehicle type distribution.
- Weather condition distribution.
- Traffic violation categories.
- Road infrastructure condition.

### 9.2 Bivariate Analysis

Bivariate analysis examines relationships between two variables.

Examples:

- Traffic speed versus accident risk score.
- Weather condition versus accident frequency.
- Road surface versus accident severity.
- City versus accident frequency.
- Peak period versus vehicle count.

### 9.3 Multivariate Analysis

Multivariate analysis examines multiple variables together.

Examples:

- Weather, lighting and road surface conditions.
- Traffic congestion, road type and vehicle count.
- Accident severity, vehicle type and weather.
- Road infrastructure condition and maintenance priority.

### 9.4 Visualization Techniques

The following visualization techniques are used where applicable:

1. Bar Chart.
2. Pie Chart.
3. Donut Chart.
4. Histogram.
5. Box Plot.
6. Count Plot.
7. Line Chart.
8. Scatter Plot.
9. Correlation Heatmap.
10. Comparative Charts.

---

## 10. MySQL Database and SQL Analysis

MySQL is used for structured data storage and analytical querying.

The project database is organized around five dataset tables.

### Database Name

`smart_city_traffic`

### Database Tables

| Table Name | Dataset |
|---|---|
| road_accidents | Road Accidents |
| city_traffic_flow | City Traffic Flow |
| road_infrastructure | Road Infrastructure |
| traffic_violations | Traffic Violations |
| weather_road_conditions | Weather and Road Conditions |

### Common Identifier

`Road_ID` is the shared road-segment identifier across the five datasets.

A separate Roads dimension table containing unique Road_ID values can be used to establish one-to-many relationships with the five dataset tables.

### Example SQL Queries

**1. Total Accident Records**

```sql
SELECT COUNT(*) AS Total_Accidents
FROM road_accidents;
```

**2. City-wise Accident Analysis**

```sql
SELECT City,
       COUNT(*) AS Total_Accidents
FROM road_accidents
GROUP BY City
ORDER BY Total_Accidents DESC;
```

**3. Accident Severity Analysis**

```sql
SELECT Accident_Severity,
       COUNT(*) AS Total_Accidents
FROM road_accidents
GROUP BY Accident_Severity;
```

**4. Average Traffic Speed**

```sql
SELECT AVG(Average_Speed_KMH)
AS Average_Traffic_Speed
FROM city_traffic_flow;
```

**5. Traffic Violation Analysis**

```sql
SELECT Violation_Type,
       COUNT(*) AS Total_Violations
FROM traffic_violations
GROUP BY Violation_Type
ORDER BY Total_Violations DESC;
```

**6. Road Infrastructure Analysis**

```sql
SELECT Condition_Category,
       COUNT(*) AS Total_Assets
FROM road_infrastructure
GROUP BY Condition_Category;
```

### Logical Database Relationship Diagram

```mermaid
erDiagram
    ROADS ||--o{ ROAD_ACCIDENTS : identifies
    ROADS ||--o{ CITY_TRAFFIC_FLOW : monitors
    ROADS ||--o{ ROAD_INFRASTRUCTURE : contains
    ROADS ||--o{ TRAFFIC_VIOLATIONS : records
    ROADS ||--o{ WEATHER_ROAD_CONDITIONS : observes

    ROADS {
        string Road_ID PK
        string Road_Name
        string City
        string State
        string Road_Type
    }

    ROAD_ACCIDENTS {
        string Accident_ID PK
        string Road_ID FK
        date Accident_Date
        string Accident_Severity
        int Number_of_Casualties
        int Number_of_Fatalities
    }

    CITY_TRAFFIC_FLOW {
        string Observation_ID PK
        string Road_ID FK
        date Observation_Date
        int Vehicle_Count
        float Average_Speed_KMH
        string Congestion_Level
    }

    ROAD_INFRASTRUCTURE {
        string Asset_ID PK
        string Road_ID FK
        string Condition_Category
        string Maintenance_Status
    }

    TRAFFIC_VIOLATIONS {
        string Violation_ID PK
        string Road_ID FK
        date Violation_Date
        string Violation_Type
        string Payment_Status
    }

    WEATHER_ROAD_CONDITIONS {
        string Environment_Record_ID PK
        string Road_ID FK
        date Observation_Date
        string Weather_Condition
        string Risk_Category
    }
```

**Note:** This is the recommended logical relationship model. The Roads dimension table must contain unique Road_ID values before these relationships are created. Avoid directly joining all five fact tables to each other because multiple records can exist for the same Road_ID.

---

## 11. Power BI Dashboard

Microsoft Power BI is used to transform the prepared datasets into interactive visual reports.

### Dashboard Objectives

- Monitor accident records.
- Analyse accident severity.
- Compare city-wise accident patterns.
- Examine traffic congestion.
- Analyse peak traffic periods.
- Monitor road infrastructure conditions.
- Analyse traffic violation categories.
- Explore weather-related road safety patterns.

### Recommended Dashboard Components

| Dashboard Component | Purpose |
|---|---|
| KPI Cards | Display important summary values |
| Bar Charts | Compare categories |
| Pie and Donut Charts | Show category distributions |
| Line Charts | Examine time-based trends |
| Stacked Bar Charts | Compare multiple categories |
| Slicers | Filter by city, date and road type |
| Tables | Display detailed records |

### Suggested Dashboard Pages

**Page 1: Traffic and Accident Overview**

- Total Accidents.
- Total Casualties.
- Total Vehicles Observed.
- Total Traffic Violations.
- Accident Severity.
- City-wise Accident Records.

**Page 2: Traffic Analysis**

- Vehicle Count.
- Average Speed.
- Congestion Level.
- Peak Period.
- Road Occupancy.

**Page 3: Infrastructure and Violations**

- Infrastructure Condition.
- Maintenance Status.
- Pothole Count.
- Violation Type.
- Fine Payment Status.

**Page 4: Weather and Road Safety**

- Weather Conditions.
- Visibility.
- Lighting Conditions.
- Road Surface Conditions.
- Road Safety Risk Category.

---

## 12. Streamlit Web Application

Streamlit is used to develop a web-based analytical application.

The application provides an interactive interface for viewing and analysing traffic and road accident information.

### 12.1 Authentication Module

The application includes:

- User Registration.
- User Login.
- Username and Email Validation.
- Password Hashing.
- Session Management.
- Logout Functionality.

SQLite is used for local user account storage through `users.db`.

### 12.2 Navigation Modules

The Streamlit application contains the following analytical sections:

| Module | Functionality |
|---|---|
| Dashboard | Overall accident and road safety overview |
| Accident Analysis | Accident severity, accident type and hotspot analysis |
| Traffic Analysis | Traffic speed, vehicle count and congestion |
| Road Infrastructure | Road condition and infrastructure analysis |
| Weather Analysis | Weather and environmental condition analysis |
| Risk Prediction | Linear Regression analysis |
| SQL Analysis | MySQL connection and SQL query execution |
| Data Explorer | Dataset inspection, filtering and downloading |
| Upload CSV | Upload and explore CSV datasets |

### 12.3 Dynamic Dashboard Filters

The application provides interactive dropdown filters for:

- Year Selection.
- City Selection.

The selected filters are applied to the dashboard data so that the relevant KPI cards, charts and analytical outputs update according to the selected year and city.

The available filter values are derived from the loaded dataset.

### 12.4 CSV Upload Functionality

Users can upload CSV files through the sidebar.

The application supports:

- CSV dataset uploading.
- Dataset replacement for analysis.
- Dataset preview.
- Record count inspection.
- Column inspection.
- Dynamic year and city filter options when the required columns exist.

The uploaded file is processed by the application during the active session.

### 12.5 Interactive Visualizations

Plotly is used to display interactive charts.

The visualizations support comparisons of accident categories, traffic patterns, infrastructure conditions and environmental factors.

### Streamlit Application Flow Diagram

```mermaid
flowchart TD
    A([Start Application]) --> B["Login / Register"]
    B --> C["Authentication"]
    C --> D["Main Dashboard"]

    D --> E["Select Year and City"]
    E --> F["Apply Global Filters"]
    F --> G["Update Analytical Views"]

    D --> H["Upload CSV"]
    H --> I["Load and Validate Dataset"]
    I --> E

    G --> J["Accident Analysis"]
    G --> K["Traffic Analysis"]
    G --> L["Road Infrastructure"]
    G --> M["Weather Analysis"]
    G --> N["Risk Prediction"]
    G --> O["SQL Analysis"]
    G --> P["Data Explorer"]

    J --> Q([Logout])
    K --> Q
    L --> Q
    M --> Q
    N --> Q
    O --> Q
    P --> Q
```

**Implementation note:** The current Streamlit application reads its default analytical CSV from its configured data path. The upload and global filter features operate on the dataset loaded by the application. The five-file preparation and MySQL/Power BI workflow are documented separately; do not assume that the Streamlit app automatically loads and joins all five raw CSVs unless that integration has been implemented.

---

## 13. Machine Learning – Linear Regression

The project includes a Linear Regression analysis to examine the relationship between traffic speed and accident risk scores.

### Model Objective

To study how traffic speed relates to the accident risk score using a simple supervised learning approach.

### Algorithm Used

**Linear Regression**

Linear Regression estimates a relationship between an independent variable and a dependent variable using a best-fit straight line.

### Model Variables

- Independent Variable (X): Traffic Speed.
- Dependent Variable (Y): Accident Risk Score.

The exact speed column must match the dataset used for training. The raw accident dataset contains `Estimated_Speed_KMH`, while the traffic-flow dataset contains `Average_Speed_KMH`.

### Model Development Steps

1. Select the required numerical columns.
2. Handle missing numerical values.
3. Separate independent and dependent variables.
4. Split the dataset into training and testing sets.
5. Train the Linear Regression model.
6. Generate predictions.
7. Evaluate the model.
8. Visualize actual and predicted values.

### Train-Test Split

The model uses an 80:20 split:

- 80% Training Data.
- 20% Testing Data.

### Model Evaluation Metrics

| Metric | Purpose |
|---|---|
| R² Score | Measures the proportion of target variation explained by the model |
| Mean Squared Error | Measures average squared prediction error |
| Mean Absolute Error | Measures average absolute prediction error |
| Root Mean Squared Error | Measures prediction error in the target's original units |

### Model Workflow Diagram

```mermaid
flowchart TD
    A["Prepared Accident Dataset"] --> B["Select Speed and Risk Score"]
    B --> C["Handle Missing Values"]
    C --> D["Separate X and Y"]
    D --> E["Train-Test Split (80:20)"]
    E --> F["Train Linear Regression"]
    F --> G["Generate Predictions"]
    G --> H["Calculate R², MSE, MAE and RMSE"]
    H --> I["Actual vs Predicted Visualization"]
    I --> J["Interpret Results"]
```

**Important limitation:** This model demonstrates an analytical relationship in the prepared dataset. Its performance must be evaluated using actual test results. A high R² score does not establish that speed causes accidents or guarantee accurate predictions on real-world traffic data.

---

## 14. Data Flow Diagram – Level 0

The following context-level Data Flow Diagram represents the interaction between the user, the analytics system and its five datasets.

```mermaid
flowchart LR
    U["USER"]

    S(("SMART CITY TRAFFIC AND ROAD SAFETY ANALYTICS SYSTEM"))

    D1[("City Traffic Flow")]
    D2[("Road Accidents")]
    D3[("Road Infrastructure")]
    D4[("Traffic Violations")]
    D5[("Weather and Road Conditions")]

    U -->|"Filters, CSV Upload and Queries"| S
    S -->|"Dashboards, Charts and Insights"| U

    S <-->|"Traffic Data"| D1
    S <-->|"Accident Data"| D2
    S <-->|"Infrastructure Data"| D3
    S <-->|"Violation Data"| D4
    S <-->|"Environmental Data"| D5
```

---

## 15. Project Folder Structure

The following is the recommended organization for the complete project.

```text
RoadAccident/
│
├── data/
│   ├── raw/
│   │   ├── city_traffic_flow.csv
│   │   ├── road_accidents.csv
│   │   ├── road_infrastructure.csv
│   │   ├── traffic_violations.csv
│   │   └── weather_road_conditions.csv
│   │
│   └── cleaned/
│       ├── city_traffic_flow_clean.csv
│       ├── road_accidents_clean.csv
│       ├── road_infrastructure_clean.csv
│       ├── traffic_violations_clean.csv
│       └── weather_road_conditions_clean.csv
│
├── scripts/
│   ├── 01_inspect.py
│   ├── 02_clean.py
│   └── 03_eda.py
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
├── excel/
│   └── traffic_analysis.xlsx
│
├── powerbi/
│   └── traffic_dashboard.pbix
│
├── smart_city_streamlit/
│   ├── app_test.py
│   ├── data/
│   │   └── RaodAcci.csv
│   ├── image/
│   │   └── loginback.png
│   └── .streamlit/
│       └── config.toml
│
├── outputs/
│   └── charts/
│
├── requirements.txt
├── README.md
└── .gitignore
```

This is a recommended project structure. Keep your existing folder names and filenames consistent with the actual files in your project. The Streamlit default filename shown above follows the path in your current application code.

---

## 16. Installation and Setup

### Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

Verify the installation:

```bash
python --version
```

### Step 2: Install Required Libraries

Open the terminal in VS Code.

```bash
pip install pandas numpy matplotlib seaborn plotly streamlit scikit-learn pymysql sqlalchemy openpyxl
```

### Step 3: Configure MySQL

1. Install MySQL Server.
2. Install MySQL Workbench.
3. Start the MySQL service.
4. Create the project database.
5. Import the cleaned datasets into their corresponding tables.
6. Verify the database connection.

Example:

```sql
CREATE DATABASE smart_city_traffic;

USE smart_city_traffic;
```

### Step 4: Run Python Analysis

Execute the relevant Python scripts from the project root.

```bash
python scripts/01_inspect.py
```

```bash
python scripts/02_clean.py
```

```bash
python scripts/03_eda.py
```

### Step 5: Run the Streamlit Application

Navigate to the Streamlit application folder:

```bash
cd smart_city_streamlit
```

Activate your virtual environment if required, then execute:

```bash
streamlit run app_test.py
```

The application normally opens at:

```text
http://localhost:8501
```

---

## 17. Requirements

The main Python dependencies are:

```text
streamlit
pandas
numpy
matplotlib
seaborn
plotly
scikit-learn
pymysql
sqlalchemy
openpyxl
```

Additional software requirements:

- Python.
- Visual Studio Code.
- Microsoft Excel.
- MySQL Server.
- MySQL Workbench.
- Power BI Desktop.

SQLite is included with Python and does not require a separate installation.

---

## 18. Key Analytical Areas

The project focuses on the following analytical areas:

**Accident Analysis**
- Accident frequency.
- Accident severity.
- Accident types.
- Vehicle involvement.
- Accident risk scores.

**Traffic Analysis**
- Traffic volume.
- Average speed.
- Congestion levels.
- Peak traffic periods.
- Road occupancy.

**Infrastructure Analysis**
- Road condition.
- Infrastructure assets.
- Potholes.
- Maintenance status.
- Maintenance priority.

**Violation Analysis**
- Violation categories.
- Vehicle types.
- Fine amounts.
- Payment status.
- Detection methods.

**Weather and Road Safety Analysis**
- Weather conditions.
- Visibility.
- Lighting.
- Road surface.
- Pedestrian activity.
- Road safety risk categories.

---

## 19. Project Limitations

1. The five datasets are synthetic and are not official government traffic records.
2. The analytical results depend on the quality and completeness of the input datasets.
3. The current Linear Regression model is a simple analytical model and requires further validation before real-world use.
4. The project focuses on descriptive analysis and exploratory relationships rather than proving accident causation.
5. Real-time traffic sensor integration and live accident feeds are outside the current project scope.
6. The application depends on compatible CSV column names and data formats.

---

## 20. Future Enhancements

The project can be extended through the following improvements:

1. Integration with verified government traffic and accident datasets.
2. Real-time traffic monitoring using IoT sensors.
3. Integration of GPS-based traffic information.
4. Advanced accident-risk prediction using Random Forest and XGBoost.
5. Live congestion monitoring and alerts.
6. Geographical hotspot identification using advanced mapping techniques.
7. Automated traffic violation monitoring.
8. Cloud-based dashboard deployment.
9. Improved road infrastructure maintenance recommendations.
10. Integration with smart city transportation management systems.

---

## 21. Conclusion

The Smart City Traffic and Road Safety Analytics System demonstrates how multiple traffic-related datasets can be processed, analysed and visualized using data analytics technologies.

By combining Excel, Python, MySQL, Power BI and Streamlit, the project provides an integrated analytical approach to understanding urban traffic patterns, road accident records, infrastructure conditions, traffic violations and environmental factors.

The interactive dashboards and analytical modules help users explore different dimensions of traffic and road safety through structured data analysis.

The project demonstrates the practical application of data cleaning, exploratory data analysis, database management, business intelligence, web application development and basic machine learning.

---

## 22. Project Information

| Field | Details |
|---|---|
| Project Title | Smart City Traffic and Road Safety Analytics System |
| Domain | Data Analytics |
| Project Type | Academic Major Project |
| Programming Language | Python |
| Database | MySQL |
| Visualization | Power BI, Plotly |
| Web Framework | Streamlit |
| Machine Learning | Linear Regression |
| Dataset Count | 5 |
| Total Records | 10,000 |

---

## 23. Author and Project Links

**Developed as an academic data analytics project.**

- Developer: [Your Name]
- GitHub Repository: [Add Your GitHub Repository URL]
- Project Demonstration: [Add Your Streamlit URL if deployed]
- Project Documentation: README.md

---

### Acknowledgement

This project was developed for academic learning and demonstration of practical data analytics techniques, including data preprocessing, database management, exploratory analysis, interactive visualization and predictive modelling.

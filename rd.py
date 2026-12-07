# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score


# Load the dataset
df = pd.read_csv('RaodAcci.csv')
'''# Display the dataset
print(df)'''

'''# Display first five records
print("\n========== FIRST FIVE RECORDS ==========")
print(df.head())

# Display last five records
print("\n========== LAST FIVE RECORDS ==========")
print(df.tail())

# Display random five records
print("\n========== RANDOM FIVE RECORDS ==========")
print(df.sample(5))

# Display number of rows and columns
print("\n========== DATASET SHAPE ==========")
print(df.shape)

# Display column names
print("\n========== COLUMN NAMES ==========")
print(df.columns)

# Display dataset information
print("\n========== DATASET INFORMATION ==========")
df.info()

# Generate statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())

# Display data types
print("\n========== DATA TYPES ==========")
print(df.dtypes)

# Count unique values
print("\n========== UNIQUE VALUES ==========")
print(df.nunique())

# Check missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Check duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())'''

# Univariate Analysis - Accident Severity(COUNT PLOT)

'''print("\n========== 1. ACCIDENT SEVERITY ==========")

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x='Accident_Severity')

plt.title('Distribution of Accident Severity')
plt.xlabel('Accident Severity')
plt.ylabel('Number of Accidents')

plt.show()

# Univariate Analysis - Vehicle Type

print("\n========== 2. VEHICLE TYPE DISTRIBUTION ==========")

vehicle_counts = df['Vehicle_Type'].value_counts()

plt.figure(figsize=(10, 6))

plt.pie(vehicle_counts,labels=None,autopct='%1.1f%%',startangle=90)

plt.title('Distribution of Accidents by Vehicle Type')

plt.legend(vehicle_counts.index,
           title='Vehicle Types',
           loc='center left',
           bbox_to_anchor=(1, 0.5))

plt.tight_layout()
plt.show()

# Univariate Analysis - Accident Type

print("\n========== 3. ACCIDENT TYPE DISTRIBUTION ==========")

accident_counts = df['Accident_Type'].value_counts()

plt.figure(figsize=(6, 5))

sns.barplot(x=accident_counts.index,
            y=accident_counts.values)

plt.title('Distribution of Accident Types')
plt.xlabel('Accident Type')
plt.ylabel('Number of Accidents')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Univariate Analysis - Accident Risk Score

print("\n========== 4. ACCIDENT RISK SCORE ==========")

plt.figure(figsize=(8, 5))

sns.histplot(data=df,
             x='Accident_Risk_Score',
             bins=20,
             kde=True)

plt.title('Distribution of Accident Risk Score')
plt.xlabel('Accident Risk Score')
plt.ylabel('Frequency')

plt.show()

# Bivariate Analysis - Accident Severity vs Weather

print("\n========== 5. ACCIDENT SEVERITY VS WEATHER ==========")

weather_data = df.groupby( 
    'Common_Observed_Weather'
)['Accident_Severity'].value_counts().unstack()

weather_data.plot(kind='line', marker='o', figsize=(10, 5))

plt.title('Accident Severity by Weather Conditions')
plt.xlabel('Weather Conditions')
plt.ylabel('Number of Accidents')

plt.legend(title='Accident Severity')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()


# Bivariate Analysis - Road Condition vs Accident Severity

print("\n========== 6. ROAD CONDITION VS ACCIDENT RISK SCORE ==========")

plt.figure(figsize=(10, 5))

sns.boxplot(data=df,
            x='Road_Condition_Category',
            y='Accident_Risk_Score',
            palette='Pastel1')

plt.title('Road Condition vs Accident Risk Score')
plt.xlabel('Road Condition')
plt.ylabel('Accident Risk Score')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Bivariate Analysis - Traffic Speed vs Accident Risk Score

print("\n========== 7. TRAFFIC SPEED VS ACCIDENT RISK SCORE ==========")

plt.figure(figsize=(10, 5))

sns.scatterplot(data=df,
                x='Avg_Traffic_Speed_KMH',
                y='Accident_Risk_Score',
                color='mediumpurple',
                s=35,
                alpha=0.6)

plt.title('Traffic Speed vs Accident Risk Score')
plt.xlabel('Average Traffic Speed (KM/H)')
plt.ylabel('Accident Risk Score')

plt.tight_layout()
plt.show()

# Bivariate Analysis - Traffic Violations vs Congestion
print("\n========== 8. TRAFFIC VIOLATIONS VS CONGESTION ==========")

data = pd.crosstab(df['Common_Violation_Type'],
                   df['Traffic_Congestion_Level'])

data.plot(kind='bar',
          figsize=(11, 5),
          color=['lightcoral', 'lightskyblue', 'lightpink'])

plt.title('Traffic Violations by Congestion Level')
plt.xlabel('Traffic Violation Type')
plt.ylabel('Number of Records')
plt.xticks(rotation=45)

plt.legend(title='Congestion Level')
plt.tight_layout()
plt.show()

# Multivariate Analysis - Road Condition, Severity and Risk Score

print("\n========== 9. ROAD CONDITION, SEVERITY AND RISK SCORE ==========")

sns.pairplot(
    data=df,
    vars=['Accident_Risk_Score',
          'Estimated_Speed_KMH',
          'Number_of_Casualties'],
    hue='Accident_Severity',
    palette=['gold', 'hotpink', 'tomato'],
    diag_kind='hist'
)

plt.show()


# Multivariate Analysis - Correlation Heatmap

print("\n========== 10. CORRELATION HEATMAP ==========")

columns = [
    'Number_of_Vehicles',
    'Number_of_Casualties',
    'Number_of_Fatalities',
    'Estimated_Speed_KMH',
    'Accident_Risk_Score',
    'Avg_Traffic_Speed_KMH',
    'Avg_Vehicle_Count',
    'Avg_Road_Safety_Risk_Score'
]

correlation = df[columns].corr()

plt.figure(figsize=(12, 8))

sns.heatmap(correlation,
            annot=True,
            cmap='Pastel1',
            fmt='.2f',
            linewidths=0.5,
            linecolor='white')

plt.title('Correlation Heatmap of Traffic and Accident Variables')

plt.tight_layout()
plt.show()'''

# LINEAR REGRESSION MODELING
# Prepare the Data for Modeling

X = df[['Weather_Condition', 'Road_Surface',
          'Lighting_Condition', 'Accident_Cause_Category']]

y = df['Accident_Risk_Score']

# Convert categorical values into numerical values
X = pd.get_dummies(X, drop_first=True)

# Split the Data into Training and Testing Sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Linear Regression Model
model = LinearRegression()
model.fit(X_train, y_train)

# Make Predictions
y_pred = model.predict(X_test)

# Evaluate the Model
r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print(f"R-squared: {r2:.2f}")
print(f"RMSE: {rmse:.2f}")

# Actual vs Predicted Graph
plt.figure(figsize=(12, 7))

plt.scatter(y_test, y_pred, color='#ff69b4',
            s=65, alpha=0.7, label='Predicted Values')

plt.plot(
    [min(y_test), max(y_test)],
    [min(y_test), max(y_test)],
    color='red', linewidth=3,
    label='Perfect Prediction Line'
)

plt.xlabel("Actual Accident Risk Score")
plt.ylabel("Predicted Accident Risk Score")
plt.title("Best Linear Regression - Actual vs Predicted")

plt.legend(loc='upper left')
plt.grid(True, alpha=0.3)
plt.show()

 
# CONNECTION OF PYMYSQL DATABASE

# STEP 2: CONNECT TO MYSQL
# --------------------------------------------------
import pymysql

# Change the password to your own MySQL password

connection = pymysql.connect(
    host="localhost",
    user="root",
    password="system"
)

cursor = connection.cursor()

# Create database
cursor.execute("CREATE DATABASE IF NOT EXISTS RoadAccidb")

# Select database
cursor.execute("USE RoadAccidb")

print("PymySQL database connected successfully!")
from sqlalchemy import create_engine

username = "root"
password = "system"
host = "localhost"
port = 3306
database = "roadaccidb"

# 1. CSV padho (apni file ka naam/path daalo)


# 2. MySQL connection
engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}")

# 3. Table banao aur data daalo
table_name="accident_data"
df.to_sql(table_name, engine, if_exists="replace", index=False)

print("Done! Rows inserted:", len(df),engine)

# SQL QUERY TO FETCH DATA FROM MYSQL DATABASE

# ==========================================
# QUERY 1: DISPLAY FIRST 10 ACCIDENT RECORDS
# ==========================================

print("\n========== 1. DISPLAY FIRST 10 ACCIDENT RECORDS ==========")

cursor.execute("""
SELECT *
FROM accident_data
LIMIT 10
""")

query1 = cursor.fetchall()
for row in query1:
    print(row)


# ==========================================
# QUERY 2: TOTAL NUMBER OF ACCIDENTS
# ==========================================

print("\n========== 2. TOTAL NUMBER OF ACCIDENTS ==========")

cursor.execute("""
SELECT COUNT(*) AS Total_Accidents
FROM accident_data
""")

query2 = cursor.fetchall()
for row in query2:
    print(row)


# ==========================================
# QUERY 3: CITY-WISE ACCIDENT ANALYSIS
# ==========================================

print("\n========== 3. CITY-WISE ACCIDENT ANALYSIS ==========")

cursor.execute("""
SELECT City, COUNT(*) AS Total_Accidents
FROM accident_data
GROUP BY City
ORDER BY Total_Accidents DESC
""")

query3 = cursor.fetchall()
for row in query3:
    print(row)


# ==========================================
# QUERY 4: ACCIDENT SEVERITY ANALYSIS
# ==========================================

print("\n========== 4. ACCIDENT SEVERITY ANALYSIS ==========")

cursor.execute("""
SELECT Accident_Severity, COUNT(*) AS Total_Accidents
FROM accident_data
GROUP BY Accident_Severity
ORDER BY Total_Accidents DESC
""")

query4 = cursor.fetchall()
for row in query4:
    print(row)


# ==========================================
# QUERY 5: ACCIDENT TYPE ANALYSIS
# ==========================================

print("\n========== 5. ACCIDENT TYPE ANALYSIS ==========")

cursor.execute("""
SELECT Accident_Type, COUNT(*) AS Total_Accidents
FROM accident_data
GROUP BY Accident_Type
ORDER BY Total_Accidents DESC
""")

query5 = cursor.fetchall()
for row in query5:
    print(row)


# ==========================================
# QUERY 6: CASUALTIES AND FATALITIES ANALYSIS
# ==========================================

print("\n========== 6. CASUALTIES AND FATALITIES ANALYSIS ==========")

cursor.execute("""
SELECT
SUM(Number_of_Casualties) AS Total_Casualties,
SUM(Number_of_Fatalities) AS Total_Fatalities
FROM accident_data
""")

query6 = cursor.fetchall()
for row in query6:
    print(row)


# ==========================================
# QUERY 7: WEATHER CONDITION VS ACCIDENTS
# ==========================================

print("\n========== 7. WEATHER CONDITION VS ACCIDENTS ==========")

cursor.execute("""
SELECT Weather_Condition, COUNT(*) AS Total_Accidents
FROM accident_data
GROUP BY Weather_Condition
ORDER BY Total_Accidents DESC
""")

query7 = cursor.fetchall()
for row in query7:
    print(row)


# ==========================================
# QUERY 8: ROAD TYPE VS AVERAGE SPEED
# ==========================================

print("\n========== 8. ROAD TYPE VS AVERAGE SPEED ==========")

cursor.execute("""
SELECT Road_Type,
ROUND(AVG(Estimated_Speed_KMH), 2) AS Average_Speed
FROM accident_data
GROUP BY Road_Type
ORDER BY Average_Speed DESC
""")

query8 = cursor.fetchall()
for row in query8:
    print(row)


# ==========================================
# QUERY 9: HIGH-RISK ACCIDENT ANALYSIS
# ==========================================

print("\n========== 9. HIGH-RISK ACCIDENT ANALYSIS ==========")

cursor.execute("""
SELECT Accident_ID, City, Accident_Type,
Accident_Severity, Accident_Risk_Score
FROM accident_data
WHERE Accident_Risk_Score >= 70
ORDER BY Accident_Risk_Score DESC
""")

query9 = cursor.fetchall()
for row in query9:
    print(row)


# ==========================================
# QUERY 10: ROAD SURFACE VS ACCIDENT RISK SCORE
# ==========================================

print("\n========== 10. ROAD SURFACE VS ACCIDENT RISK SCORE ==========")

cursor.execute("""
SELECT Road_Surface,
ROUND(AVG(Accident_Risk_Score), 2) AS Average_Risk_Score
FROM accident_data
GROUP BY Road_Surface
ORDER BY Average_Risk_Score DESC
""")

query10 = cursor.fetchall()
for row in query10:
    print(row)

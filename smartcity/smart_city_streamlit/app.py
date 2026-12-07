
# ============================================================
# SMART CITY TRAFFIC AND ROAD SAFETY ANALYTICS SYSTEM
# ============================================================


# -------------------- 1. IMPORT LIBRARIES --------------------

import streamlit as st
import pandas as pd
import numpy as np
import sqlite3
import hashlib
import secrets
import hmac
import base64
import pymysql

from pathlib import Path

import plotly.express as px
import plotly.graph_objects as go

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_squared_error,
    mean_absolute_error,
    r2_score
)


# -------------------- 2. PAGE CONFIGURATION --------------------

st.set_page_config(
    page_title="Smart City Traffic Analytics",
    page_icon="🚦",
    layout="wide"
)


# -------------------- 3. PROJECT PATHS --------------------

BASE_DIR = Path(__file__).resolve().parent

IMAGE_PATH = BASE_DIR / "image" / "loginback.png"

DATA_PATH = BASE_DIR / "data" / "RaodAcci.csv"


# -------------------- 4. PASTEL THEME DESIGN --------------------

st.markdown("""
<style>

.stApp {
    background-color: #FFFFFF;
    color: #263B62;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #E9DADD 0%,
        #E8DDF5 55%,
        #F8E7ED 100%
    ) !important;
    border-right: 2px solid #D8B8CE;
}

[data-testid="stSidebar"] * {
    color: #172F59 !important;
    font-weight: 700;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #000000 !important;
    font-weight: 800 !important;
}

.stApp p,
.stApp label {
    color: #000000 !important;
    font-weight: 700 !important;
}

/* Input fields */

.stTextInput input,
.stNumberInput input {
    background-color: #263B62 !important;
    color: #FFFFFF !important;
    font-weight: 700 !important;
    border: 1px solid #A8CCF5 !important;
    border-radius: 10px !important;
}

.stTextInput input::placeholder {
    color: #E9DDF5 !important;
    opacity: 1 !important;
}

.stTextInput label {
    color: #263B62 !important;
    font-weight: 700 !important;
}

/* KPI cards */

[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E8CFE0 !important;
    border-radius: 15px !important;
    padding: 18px !important;
    box-shadow: 0 4px 12px rgba(38,59,98,0.08);
}

[data-testid="stMetric"] * {
    color: #000000 !important;
    font-weight: 800 !important;
}

/* Buttons */

.stButton > button {
    background-color: #F4C2D7 !important;
    color: #000000 !important;
    font-weight: 800 !important;
    border-radius: 10px !important;
    border: 1px solid #D8B8CE !important;
}

.stButton > button:hover {
    background-color: #E8DDF5 !important;
    color: #172F59 !important;
}

/* Download button */

.stDownloadButton > button {
    background-color: #DCC8EB !important;
    color: #000000 !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
}

/* Sidebar welcome card */

.welcome-card {
    background: #FFFFFF;
    border: 1px solid #D8B8CE;
    border-radius: 20px;
    padding: 22px 15px;
    margin: 28px 0;
    text-align: center;
    box-shadow: 0 5px 18px rgba(38,59,98,0.10);
    color: #172F59 !important;
    font-size: 17px;
    font-weight: 900;
}

/* Sidebar navigation */

section[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 9px;
}

section[data-testid="stSidebar"] [role="radiogroup"] label {
    background: rgba(255,255,255,0.55);
    border: 1px solid transparent;
    border-radius: 12px;
    padding: 9px 12px;
}

section[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #FFFFFF !important;
    border: 1px solid #D8B8CE !important;
}

/* Alert messages */

[data-testid="stAlert"] {
    background-color: #F8E1EB;
}

[data-testid="stAlert"] * {
    color: #000000 !important;
    font-weight: 700 !important;
}

</style>
""", unsafe_allow_html=True)


# -------------------- 5. PASTEL COLOUR PALETTE --------------------

pastel_colors = [
    "#F49AB8",
    "#A8CCF5",
    "#FFD0A8",
    "#C8B8F0",
    "#A8DED2",
    "#F7C6DC",
    "#B8C9E8"
]


# -------------------- 6. CHART DESIGN FUNCTION --------------------

def format_chart(fig, height=400):

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Arial",
            size=13,
            color="#000000"
        ),
        title_font=dict(
            size=19,
            color="#000000"
        ),
        height=height
    )

    fig.update_xaxes(
        color="#000000",
        title_font=dict(color="#000000"),
        tickfont=dict(color="#000000")
    )

    fig.update_yaxes(
        color="#000000",
        title_font=dict(color="#000000"),
        tickfont=dict(color="#000000")
    )

    return fig


# -------------------- 7. DATABASE CONNECTION --------------------

conn = sqlite3.connect(
    "users.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    email TEXT UNIQUE,
    password TEXT,
    salt TEXT
)
""")

conn.commit()


# -------------------- 8. PASSWORD SECURITY --------------------

def hash_password(password, salt):

    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        200000
    ).hex()


# -------------------- 9. USER REGISTRATION FUNCTION --------------------

def register_user(username, email, password):

    salt = secrets.token_hex(16)

    hashed_password = hash_password(
        password,
        salt
    )

    try:

        cursor.execute("""
            INSERT INTO users(
                username,
                email,
                password,
                salt
            )
            VALUES (?, ?, ?, ?)
        """, (
            username,
            email,
            hashed_password,
            salt
        ))

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False


# -------------------- 10. USER LOGIN FUNCTION --------------------

def login_user(username, password):

    cursor.execute("""
        SELECT username, password, salt
        FROM users
        WHERE username = ? OR email = ?
    """, (username, username))

    result = cursor.fetchone()

    if result:

        saved_username, saved_password, salt = result

        entered_password = hash_password(
            password,
            salt
        )

        if hmac.compare_digest(
            entered_password,
            saved_password
        ):

            return saved_username

    return None


# -------------------- 11. SESSION STATE --------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# -------------------- 12. LOGIN BACKGROUND IMAGE --------------------

def set_login_background():

    if IMAGE_PATH.exists():

        with open(IMAGE_PATH, "rb") as image_file:

            encoded_image = base64.b64encode(
                image_file.read()
            ).decode()

        st.markdown(
            f"""
            <style>
            .stApp {{
                background-image: url(
                    "data:image/png;base64,{encoded_image}"
                );
                background-size: cover;
                background-position: center;
                background-repeat: no-repeat;
                background-attachment: fixed;
            }}
            </style>
            """,
            unsafe_allow_html=True
        )


# -------------------- 13. LOGIN AND REGISTER PAGE --------------------

def authentication_page():

    set_login_background()

    st.markdown(
        "<h1 style='text-align:center;'>🚦 Smart City Traffic</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h3 style='text-align:center;'>Traffic & Road Safety Analytics System</h3>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;color:#263B62;'>"
        "A smarter approach to urban road safety"
        "</p>",
        unsafe_allow_html=True
    )

    st.write("")

    left, center, right = st.columns([1, 1.5, 1])

    with center:

        login_tab, register_tab = st.tabs([
            "Login",
            "Register"
        ])

        # -------------------- 13A. LOGIN FORM --------------------

        with login_tab:

            st.subheader("Welcome Back!")

            username = st.text_input(
                "Username or Email",
                key="login_username"
            )

            password = st.text_input(
                "Password",
                type="password",
                key="login_password"
            )

            if st.button(
                "Login",
                use_container_width=True
            ):

                user = login_user(
                    username,
                    password
                )

                if user:

                    st.session_state.logged_in = True

                    st.session_state.username = user

                    st.success("Login successful!")

                    st.rerun()

                else:

                    st.error("Invalid username or password.")

        # -------------------- 13B. REGISTER FORM --------------------

        with register_tab:

            st.subheader("Create Your Account")

            new_username = st.text_input(
                "Choose Username",
                key="register_username"
            )

            new_email = st.text_input(
                "Email Address",
                key="register_email"
            )

            new_password = st.text_input(
                "Create Password",
                type="password",
                key="register_password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                key="confirm_password"
            )

            if st.button(
                "Register",
                use_container_width=True
            ):

                if not all([
                    new_username.strip(),
                    new_email.strip(),
                    new_password
                ]):

                    st.warning("Please fill in all fields.")

                elif "@" not in new_email:

                    st.warning("Please enter a valid email address.")

                elif len(new_password) < 8:

                    st.warning(
                        "Password must contain at least 8 characters."
                    )

                elif new_password != confirm_password:

                    st.error("Passwords do not match.")

                else:

                    success = register_user(
                        new_username.strip(),
                        new_email.strip().lower(),
                        new_password
                    )

                    if success:

                        st.success(
                            "Registration successful! Please log in."
                        )

                    else:

                        st.error(
                            "Username or email already exists."
                        )


# -------------------- 14. APPLICATION START --------------------

if not st.session_state.logged_in:

    authentication_page()

    st.stop()


# ============================================================
# 15. SIDEBAR - SMART CITY DESIGN
# ============================================================



# -------------------- SIDEBAR BRANDING --------------------

st.sidebar.markdown("""
<div style="text-align:center; padding:25px 10px 15px 10px;">
<div style="font-size:45px;">🚦</div>
<h1 style="color:#172F59; font-size:27px; font-weight:900; margin:5px 0;">
SMART CITY
</h1>
<p style="color:#263B62; font-size:15px; font-weight:800;">
Traffic & Road Safety Analytics
</p>
<div style="height:3px; background:linear-gradient(90deg,#F49AB8,#C8B8F0,#A8CCF5); border-radius:10px; margin-top:25px;"></div>
</div>
""", unsafe_allow_html=True)



# -------------------- 15B. WELCOME CARD --------------------

st.sidebar.markdown(
    f"""
    <div class="welcome-card">
        ✨ Welcome back!<br>
        {st.session_state.username}!
    </div>
    """,
    unsafe_allow_html=True
)


# -------------------- 15C. NAVIGATION --------------------

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Accident Analysis",
        "Traffic Analysis",
        "Road Infrastructure",
        "Weather Analysis",
        "Risk Prediction",
        "SQL Analysis",
        "Data Explorer"
    ],
    index=0,
    key="main_navigation",
    label_visibility="collapsed"
)


# -------------------- 15D. LOGOUT BUTTON --------------------

st.sidebar.markdown("---")

if st.sidebar.button(
    "Logout",
    use_container_width=True
):

    st.session_state.logged_in = False

    st.session_state.username = ""

    st.rerun()


# ============================================================
# 16. LOAD DATASET
# ============================================================

if not DATA_PATH.exists():

    st.error(
        f"Dataset not found: {DATA_PATH}"
    )

    st.stop()


try:

    df = pd.read_csv(DATA_PATH)

except Exception as e:

    st.error(f"Unable to load dataset: {e}")

    st.stop()


# -------------------- 16A. CONVERT DATE COLUMN --------------------

if "Accident_Date" in df.columns:

    df["Accident_Date"] = pd.to_datetime(
        df["Accident_Date"],
        errors="coerce",
        dayfirst=True
    )







# ============================================================
# 18. REUSABLE CATEGORY CHART
# ============================================================

def make_count_chart(column, title):

    if column not in df.columns:

        st.warning(
            f"{column} column is not available."
        )

        return

    chart_data = (
        df[column]
        .fillna("Unknown")
        .astype(str)
        .value_counts()
        .head(10)
        .rename_axis(column)
        .reset_index(name="Accident Count")
    )

    if chart_data.empty:

        st.info("No data available for this chart.")

        return

    fig = px.bar(
        chart_data,
        x=column,
        y="Accident Count",
        color=column,
        color_discrete_sequence=pastel_colors,
        title=title,
        text="Accident Count"
    )

    fig.update_layout(
        showlegend=False
    )

    fig.update_traces(
        textposition="outside"
    )

    fig = format_chart(fig)

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ============================================================
# 19. DASHBOARD HOMEPAGE
# ============================================================

if page == "Dashboard":

    # -------------------- 19A. DASHBOARD HEADER --------------------

    st.title(
        "🚦 Smart City Traffic & Road Safety Analytics System"
    )

    st.subheader(
        "Welcome to your Traffic Analytics Dashboard"
    )

    st.write(
        "Explore accident patterns, traffic conditions, "
        "road safety indicators and geographical hotspots."
    )

    st.divider()

    # -------------------- 19B. KPI CALCULATIONS --------------------

    total_accidents = len(df)

    casualties = (
        pd.to_numeric(
            df["Number_of_Casualties"],
            errors="coerce"
        ).fillna(0).sum()
        if "Number_of_Casualties" in df.columns
        else 0
    )

    fatalities = (
        pd.to_numeric(
            df["Number_of_Fatalities"],
            errors="coerce"
        ).fillna(0).sum()
        if "Number_of_Fatalities" in df.columns
        else 0
    )

    risk = (
        pd.to_numeric(
            df["Accident_Risk_Score"],
            errors="coerce"
        ).mean()
        if "Accident_Risk_Score" in df.columns
        else np.nan
    )

    # -------------------- 19C. KPI CARDS --------------------

    st.subheader("Road Safety Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Accidents",
        f"{total_accidents:,}"
    )

    c2.metric(
        "Total Casualties",
        f"{casualties:,.0f}"
    )

    c3.metric(
        "Total Fatalities",
        f"{fatalities:,.0f}"
    )

    c4.metric(
        "Average Risk Score",
        f"{risk:.2f}" if pd.notna(risk) else "N/A"
    )

    st.divider()

    # -------------------- 19D. ACCIDENT SEVERITY CHART --------------------

    st.subheader("Accident Severity Distribution")

    if "Accident_Severity" in df.columns:

        severity = (
            df["Accident_Severity"]
            .fillna("Unknown")
            .value_counts()
            .reset_index()
        )

        severity.columns = [
            "Severity",
            "Accident Count"
        ]

        fig = px.bar(
            severity,
            x="Severity",
            y="Accident Count",
            color="Severity",
            color_discrete_sequence=pastel_colors,
            text="Accident Count",
            title="Accidents by Severity"
        )

        fig.update_layout(
            showlegend=False
        )

        fig.update_traces(
            textposition="outside"
        )

        fig = format_chart(fig)

        st.plotly_chart(
            fig,
            use_container_width=True,
            key="accident_severity_chart"
        )

    st.divider()

    # -------------------- 19E. YEAR-WISE ACCIDENT TREND --------------------

    st.subheader("Year-wise Accident Trend")

    if "Accident_Date" in df.columns:

        trend = (
            df.dropna(subset=["Accident_Date"])
            .assign(
                Year=lambda x: x["Accident_Date"].dt.year
            )
            .groupby("Year")
            .size()
            .reset_index(name="Accident Count")
        )

        if not trend.empty:

            trend_fig = px.line(
                trend,
                x="Year",
                y="Accident Count",
                markers=True,
                title="Annual Accident Records",
                color_discrete_sequence=["#B45AA6"]
            )

            trend_fig.update_traces(
                line=dict(width=4),
                marker=dict(size=10)
            )

            trend_fig = format_chart(trend_fig)

            st.plotly_chart(
                trend_fig,
                use_container_width=True
            )

    st.divider()

    # -------------------- 19F. DATASET PREVIEW --------------------

    st.subheader("Recent Accident Records")

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# 20. ACCIDENT ANALYSIS
# ============================================================

elif page == "Accident Analysis":

    st.title("Accident Analysis")

    st.write(
        "Analyse accident severity, vehicle involvement, "
        "accident types and geographical hotspots."
    )

    st.divider()

    # -------------------- 20A. SEVERITY ANALYSIS --------------------

    st.subheader("Accident Severity Distribution")

    if "Accident_Severity" in df.columns:

        severity = (
            df["Accident_Severity"]
            .fillna("Unknown")
            .value_counts()
        )

        fig = px.pie(
            values=severity.values,
            names=severity.index,
            hole=0.5,
            color_discrete_sequence=pastel_colors,
            title="Accident Severity"
        )

        fig.update_traces(
            textinfo="label+percent",
            textfont=dict(
                color="#000000",
                size=13
            )
        )

        fig = format_chart(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # -------------------- 20B. ACCIDENT TYPE --------------------

    make_count_chart(
        "Accident_Type",
        "Accident Type Analysis"
    )

    # -------------------- 20C. VEHICLE TYPE --------------------

    make_count_chart(
        "Vehicle_Type",
        "Accidents by Vehicle Type"
    )

    st.divider()

    # -------------------- 20D. INDIA HOTSPOT MAP --------------------

    st.subheader("Indian Accident Hotspot Map")

    st.write(
        "Explore the geographical distribution of accident "
        "records across India."
    )

    if (
        "Latitude" in df.columns
        and "Longitude" in df.columns
    ):

        map_data = df.copy()

        map_data["Latitude"] = pd.to_numeric(
            map_data["Latitude"],
            errors="coerce"
        )

        map_data["Longitude"] = pd.to_numeric(
            map_data["Longitude"],
            errors="coerce"
        )

        map_data = map_data.dropna(
            subset=["Latitude", "Longitude"]
        )

        map_data = map_data[
            map_data["Latitude"].between(6, 38)
            & map_data["Longitude"].between(68, 98)
        ]

        if not map_data.empty:

            hover_columns = [
                col for col in [
                    "City",
                    "State",
                    "Accident_Severity",
                    "Accident_Type",
                    "Accident_Date",
                    "Number_of_Casualties"
                ]
                if col in map_data.columns
            ]

            map_fig = px.scatter_map(
                map_data,
                lat="Latitude",
                lon="Longitude",
                color=(
                    "Accident_Severity"
                    if "Accident_Severity" in map_data.columns
                    else None
                ),
                hover_name=(
                    "City"
                    if "City" in map_data.columns
                    else None
                ),
                hover_data=hover_columns,
                zoom=3.5,
                center={
                    "lat": 22.5,
                    "lon": 79.0
                },
                map_style="open-street-map",
                color_discrete_sequence=pastel_colors,
                title="Accident Hotspots Across India"
            )

            map_fig.update_layout(
                paper_bgcolor="#FFFFFF",
                font=dict(color="#000000"),
                height=600,
                margin=dict(
                    l=0,
                    r=0,
                    t=55,
                    b=0
                )
            )

            st.plotly_chart(
                map_fig,
                use_container_width=True
            )

            st.caption(
                f"Map contains {len(map_data):,} records "
                "with valid coordinates within the selected India bounds."
            )

        else:

            st.warning(
                "No valid Indian coordinates found in the dataset."
            )

    else:

        st.warning(
            "Latitude and Longitude columns are required for this map."
        )


# ============================================================
# 21. TRAFFIC ANALYSIS
# ============================================================

elif page == "Traffic Analysis":

    st.title("Traffic Analysis")

    st.write(
        "Explore traffic congestion, city-wise traffic "
        "and average vehicle speed."
    )

    st.divider()

    # -------------------- 21A. CITY-WISE ANALYSIS --------------------

    make_count_chart(
        "City",
        "Accident Records by City"
    )

    # -------------------- 21B. CONGESTION ANALYSIS --------------------

    make_count_chart(
        "Traffic_Congestion_Level",
        "Traffic Congestion Level"
    )

    # -------------------- 21C. VEHICLE TYPE --------------------

    make_count_chart(
        "Vehicle_Type",
        "Traffic by Vehicle Type"
    )

    # -------------------- 21D. TRAFFIC SPEED --------------------

    if "Avg_Traffic_Speed_KMH" in df.columns:

        speed = pd.to_numeric(
            df["Avg_Traffic_Speed_KMH"],
            errors="coerce"
        ).dropna()

        if not speed.empty:

            c1, c2 = st.columns(2)

            c1.metric(
                "Average Traffic Speed (KM/H)",
                f"{speed.mean():.2f}"
            )

            c2.metric(
                "Maximum Traffic Speed (KM/H)",
                f"{speed.max():.2f}"
            )

            speed_data = pd.DataFrame({
                "Avg_Traffic_Speed_KMH": speed
            })

            fig = px.histogram(
                speed_data,
                x="Avg_Traffic_Speed_KMH",
                title="Traffic Speed Distribution",
                color_discrete_sequence=["#A8CCF5"]
            )

            fig = format_chart(fig)

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info("No valid traffic speed values available.")


# ============================================================
# 22. ROAD INFRASTRUCTURE
# ============================================================

elif page == "Road Infrastructure":

    st.title("Road Infrastructure Analysis")

    st.write(
        "Explore road surfaces, road types and junction conditions."
    )

    st.divider()

    # -------------------- 22A. ROAD SURFACE --------------------

    make_count_chart(
        "Road_Surface",
        "Accidents by Road Surface"
    )

    # -------------------- 22B. ROAD TYPE --------------------

    make_count_chart(
        "Road_Type",
        "Accidents by Road Type"
    )

    # -------------------- 22C. JUNCTION TYPE --------------------

    make_count_chart(
        "Junction_Type",
        "Accidents by Junction Type"
    )

    # -------------------- 22D. ROAD SURFACE VS SEVERITY --------------------

    if (
        "Road_Surface" in df.columns
        and "Accident_Severity" in df.columns
    ):

        road_data = (
            df.groupby(
                ["Road_Surface", "Accident_Severity"]
            )
            .size()
            .reset_index(name="Accident Count")
        )

        fig = px.bar(
            road_data,
            x="Road_Surface",
            y="Accident Count",
            color="Accident_Severity",
            barmode="group",
            title="Road Surface vs Accident Severity",
            color_discrete_sequence=pastel_colors
        )

        fig = format_chart(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ============================================================
# 23. WEATHER ANALYSIS
# ============================================================

elif page == "Weather Analysis":

    st.title("Weather Impact Analysis")

    st.write(
        "Understand how weather conditions relate to road accidents."
    )

    st.divider()

    # -------------------- 23A. WEATHER CONDITION --------------------

    make_count_chart(
        "Weather_Condition",
        "Accidents by Weather Condition"
    )

    # -------------------- 23B. LIGHTING CONDITION --------------------

    make_count_chart(
        "Lighting_Condition",
        "Accidents by Lighting Condition"
    )

    # -------------------- 23C. RAINFALL ANALYSIS --------------------

    rain_column = None

    if "Rain_mm" in df.columns:

        rain_column = "Rain_mm"

    elif "Rainfall_mm" in df.columns:

        rain_column = "Rainfall_mm"

    if rain_column:

        rainfall = pd.to_numeric(
            df[rain_column],
            errors="coerce"
        ).dropna()

        if not rainfall.empty:

            c1, c2 = st.columns(2)

            c1.metric(
                "Average Rainfall (mm)",
                f"{rainfall.mean():.2f}"
            )

            c2.metric(
                "Maximum Rainfall (mm)",
                f"{rainfall.max():.2f}"
            )

            rainfall_data = pd.DataFrame({
                rain_column: rainfall
            })

            fig = px.histogram(
                rainfall_data,
                x=rain_column,
                title="Rainfall Distribution",
                color_discrete_sequence=["#A8CCF5"]
            )

            fig = format_chart(fig)

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info("No valid rainfall values available.")

    else:

        st.warning(
            "Rain_mm or Rainfall_mm column is not available."
        )


# ============================================================
# 24. RISK PREDICTION
# ============================================================

elif page == "Risk Prediction":

    st.title("Accident Risk Prediction")

    st.write(
        "Linear Regression analysis between vehicle speed "
        "and accident risk score."
    )

    st.divider()

    required = [
        "Estimated_Speed_KMH",
        "Accident_Risk_Score"
    ]

    if all(col in df.columns for col in required):

        model_data = df[required].apply(
            pd.to_numeric,
            errors="coerce"
        ).dropna()

        if len(model_data) >= 5:

            X = model_data[["Estimated_Speed_KMH"]]

            y = model_data["Accident_Risk_Score"]

            X_train, X_test, y_train, y_test = train_test_split(
                X,
                y,
                test_size=0.2,
                random_state=42
            )

            model = LinearRegression()

            model.fit(
                X_train,
                y_train
            )

            prediction = model.predict(X_test)

            r2 = r2_score(
                y_test,
                prediction
            )

            mse = mean_squared_error(
                y_test,
                prediction
            )

            mae = mean_absolute_error(
                y_test,
                prediction
            )

            rmse = np.sqrt(mse)

            # -------------------- 24A. MODEL PERFORMANCE --------------------

            c1, c2, c3, c4 = st.columns(4)

            c1.metric(
                "R² Score",
                f"{r2:.3f}"
            )

            c2.metric(
                "Mean Squared Error",
                f"{mse:.3f}"
            )

            c3.metric(
                "Mean Absolute Error",
                f"{mae:.3f}"
            )

            c4.metric(
                "Root Mean Squared Error",
                f"{rmse:.3f}"
            )

            st.divider()

            # -------------------- 24B. REGRESSION GRAPH --------------------

            sorted_data = model_data.sort_values(
                "Estimated_Speed_KMH"
            )

            fig = px.scatter(
                model_data,
                x="Estimated_Speed_KMH",
                y="Accident_Risk_Score",
                title="Vehicle Speed vs Accident Risk",
                color_discrete_sequence=["#F49AB8"]
            )

            fig.add_scatter(
                x=sorted_data["Estimated_Speed_KMH"],
                y=model.predict(
                    sorted_data[["Estimated_Speed_KMH"]]
                ),
                mode="lines",
                name="Regression Line",
                line=dict(
                    color="#8061A8",
                    width=3
                )
            )

            fig = format_chart(fig)

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            # -------------------- 24C. RISK PREDICTION INPUT --------------------

            st.subheader("Predict Accident Risk")

            speed_input = st.number_input(
                "Enter Estimated Vehicle Speed (KMH)",
                min_value=0.0,
                max_value=200.0,
                value=40.0,
                step=1.0
            )

            if st.button("Predict Risk"):

                predicted_risk = model.predict(
                    pd.DataFrame({
                        "Estimated_Speed_KMH": [speed_input]
                    })
                )[0]

                st.success(
                    f"Predicted Accident Risk Score: {predicted_risk:.2f}"
                )

        else:

            st.warning(
                "Not enough valid records for regression. "
                "At least 5 records are required."
            )

    else:

        st.warning(
            "Required speed or risk score columns are missing."
        )



# ============================================================
# 18. SQL ANALYSIS - PYMYSQL DATABASE CONNECTION
# ============================================================

elif page == "SQL Analysis":

    st.title("SQL Query Analysis")

    st.write(
        "Connect to your MySQL database and execute "
        "queries on your road accident dataset."
    )

    st.divider()

    # -------------------- 18A. DATABASE CONNECTION DETAILS --------------------

    st.subheader("MySQL Database Connection")

    col1, col2 = st.columns(2)

    with col1:

        host = st.text_input(
            "Host",
            value="localhost"
        )

        user = st.text_input(
            "User",
            value="root"
        )

    with col2:

        password = st.text_input(
            "Password",
            type="password"
        )

        database = st.text_input(
            "Database",
            value="roadaccidb"
        )

    # -------------------- 18B. CONNECT TO MYSQL --------------------

    if st.button("Connect to MySQL"):

        try:

            connection = pymysql.connect(
                host=host,
                user=user,
                password=password,
                database=database,
                cursorclass=pymysql.cursors.DictCursor
            )

            connection.close()

            st.session_state.mysql_connected = True
            st.session_state.mysql_host = host
            st.session_state.mysql_user = user
            st.session_state.mysql_password = password
            st.session_state.mysql_database = database

            # White background success message

            st.markdown("""
            <div style="
                background-color: #FFFFFF;
                color: #000000;
                padding: 18px;
                border-radius: 12px;
                border: 1px solid #D8B8CE;
                font-weight: 800;
                font-size: 16px;
                margin-top: 10px;
            ">
                MySQL Database Connected Successfully!
            </div>
            """, unsafe_allow_html=True)

        except Exception as e:

            st.session_state.mysql_connected = False

            st.markdown(f"""
            <div style="
                background-color: #FFFFFF;
                color: #000000;
                padding: 18px;
                border-radius: 12px;
                border: 1px solid #F49AB8;
                font-weight: 800;
                margin-top: 10px;
            ">
                MySQL Connection Failed: {e}
            </div>
            """, unsafe_allow_html=True)

    st.divider()

    # -------------------- 18C. SQL QUERY SELECTION --------------------

    st.subheader("Select SQL Query")

    queries = {

        "1 - Total Accident Records": """
SELECT COUNT(*) AS Total_Accidents
FROM accident_data;
""",

        "2 - Accidents by City": """
SELECT City,
       COUNT(*) AS Total_Accidents
FROM accident_data
GROUP BY City
ORDER BY Total_Accidents DESC;
""",

        "3 - Accidents by Severity": """
SELECT Accident_Severity,
       COUNT(*) AS Total_Accidents
FROM accident_data
GROUP BY Accident_Severity
ORDER BY Total_Accidents DESC;
""",

        "4 - Total Casualties and Fatalities": """
SELECT
    SUM(Number_of_Casualties) AS Total_Casualties,
    SUM(Number_of_Fatalities) AS Total_Fatalities
FROM accident_data;
""",

        "5 - Accidents by Vehicle Type": """
SELECT Vehicle_Type,
       COUNT(*) AS Total_Accidents
FROM accident_data
GROUP BY Vehicle_Type
ORDER BY Total_Accidents DESC;
""",

        "6 - Accidents by Weather Condition": """
SELECT Weather_Condition,
       COUNT(*) AS Total_Accidents
FROM accident_data
GROUP BY Weather_Condition
ORDER BY Total_Accidents DESC;
""",

        "7 - Accidents by Road Surface": """
SELECT Road_Surface,
       COUNT(*) AS Total_Accidents
FROM accident_data
GROUP BY Road_Surface
ORDER BY Total_Accidents DESC;
""",

        "8 - Average Accident Risk Score": """
SELECT AVG(Accident_Risk_Score)
AS Average_Risk_Score
FROM accident_data;
""",

        "9 - Top 10 Accident Types": """
SELECT Accident_Type,
       COUNT(*) AS Total_Accidents
FROM accident_data
GROUP BY Accident_Type
ORDER BY Total_Accidents DESC
LIMIT 10;
""",

        "10 - Year-wise Accident Records": """
SELECT YEAR(Accident_Date) AS Accident_Year,
       COUNT(*) AS Total_Accidents
FROM accident_data
WHERE Accident_Date IS NOT NULL
GROUP BY YEAR(Accident_Date)
ORDER BY Accident_Year;
"""

    }

    selected_query = st.selectbox(
        "Choose Query",
        list(queries.keys())
    )

    # -------------------- 18D. DISPLAY SELECTED SQL QUERY --------------------

    st.subheader("SQL Query")

    sql_query = queries[selected_query]

    st.code(
        sql_query,
        language="sql"
    )

    # -------------------- 18E. EXECUTE SQL QUERY --------------------

    if st.button("Execute Query"):

        if not st.session_state.get(
            "mysql_connected", False
        ):

            # White warning message

            st.markdown("""
            <div style="
                background-color: #FFFFFF;
                color: #000000;
                padding: 16px;
                border-radius: 12px;
                border: 1px solid #FFD0A8;
                font-weight: 800;
            ">
                Please connect to MySQL first.
            </div>
            """, unsafe_allow_html=True)

        else:

            try:

                connection = pymysql.connect(
                    host=st.session_state.mysql_host,
                    user=st.session_state.mysql_user,
                    password=st.session_state.mysql_password,
                    database=st.session_state.mysql_database,
                    cursorclass=pymysql.cursors.DictCursor
                )

                with connection.cursor() as cursor:

                    cursor.execute(sql_query)

                    records = cursor.fetchall()

                    result_df = pd.DataFrame(records)

                connection.close()

                # -------------------- 18F. DISPLAY RESULTS --------------------

                st.subheader("Query Results")

                if not result_df.empty:

                    # White background query success message

                    st.markdown(f"""
                    <div style="
                        background-color: #FFFFFF;
                        color: #000000;
                        padding: 18px;
                        border-radius: 12px;
                        border: 1px solid #D8B8CE;
                        font-weight: 800;
                        font-size: 16px;
                        margin-bottom: 15px;
                    ">
                        Query executed successfully!
                        {len(result_df)} result rows returned.
                    </div>
                    """, unsafe_allow_html=True)

                    # Display SQL result table

                    st.dataframe(
                        result_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    # -------------------- DOWNLOAD QUERY RESULT --------------------

                    st.download_button(
                        "Download Query Result",
                        data=result_df.to_csv(
                            index=False
                        ).encode("utf-8"),
                        file_name="SQL_Query_Result.csv",
                        mime="text/csv"
                    )

                else:

                    st.markdown("""
                    <div style="
                        background-color: #FFFFFF;
                        color: #000000;
                        padding: 16px;
                        border-radius: 12px;
                        border: 1px solid #D8B8CE;
                        font-weight: 800;
                    ">
                        Query executed successfully, but no records were returned.
                    </div>
                    """, unsafe_allow_html=True)

            except Exception as e:

                st.markdown(f"""
                <div style="
                    background-color: #FFFFFF;
                    color: #000000;
                    padding: 18px;
                    border-radius: 12px;
                    border: 1px solid #F49AB8;
                    font-weight: 800;
                ">
                    SQL Execution Error: {e}
                </div>
                """, unsafe_allow_html=True)


# ============================================================
# 26. DATA EXPLORER
# ============================================================

elif page == "Data Explorer":

    st.title("Accident Data Explorer")

    st.write(
        "Search, filter and download your accident dataset."
    )

    st.divider()

    # -------------------- 26A. DATASET SUMMARY --------------------

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Rows",
        f"{df.shape[0]:,}"
    )

    c2.metric(
        "Total Columns",
        f"{df.shape[1]:,}"
    )

    c3.metric(
        "Missing Values",
        f"{df.isnull().sum().sum():,}"
    )

    filtered_data = df.copy()

    # -------------------- 26B. CITY FILTER --------------------

    if "City" in df.columns:

        cities = sorted(
            df["City"]
            .dropna()
            .astype(str)
            .unique()
        )

        selected_cities = st.multiselect(
            "Select City",
            cities,
            key="explorer_city"
        )

        if selected_cities:

            filtered_data = filtered_data[
                filtered_data["City"]
                .astype(str)
                .isin(selected_cities)
            ]

    # -------------------- 26C. SEVERITY FILTER --------------------

    if "Accident_Severity" in df.columns:

        severities = sorted(
            df["Accident_Severity"]
            .dropna()
            .astype(str)
            .unique()
        )

        selected_severity = st.multiselect(
            "Select Accident Severity",
            severities,
            key="explorer_severity"
        )

        if selected_severity:

            filtered_data = filtered_data[
                filtered_data["Accident_Severity"]
                .astype(str)
                .isin(selected_severity)
            ]

    # -------------------- 26D. DISPLAY FILTERED DATASET --------------------

    st.subheader("Filtered Dataset")

    st.write(
        f"Records displayed: {len(filtered_data):,}"
    )

    st.dataframe(
        filtered_data,
        use_container_width=True,
        hide_index=True
    )

    # -------------------- 26E. DOWNLOAD FILTERED DATASET --------------------

    st.download_button(
        "Download Filtered CSV",
        data=filtered_data.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="Filtered_Road_Accident_Data.csv",
        mime="text/csv"
    )

    st.divider()

    # -------------------- 26F. MISSING VALUE REPORT --------------------

    st.subheader("Missing Value Report")

    missing = (
        df.isnull()
        .sum()
        .reset_index()
    )

    missing.columns = [
        "Column Name",
        "Missing Values"
    ]

    st.dataframe(
        missing,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# END OF SMART CITY TRAFFIC AND ROAD SAFETY ANALYTICS SYSTEM
# ============================================================

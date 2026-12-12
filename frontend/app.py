
import streamlit as st
import plotly.express as px
import pandas as pd

from data_loader import load_flights


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Voyage Analytics",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 38px;
        font-weight: 750;
        color: #1e293b;
    }

    .subtitle {
        font-size: 16px;
        color: #64748b;
        margin-bottom: 20px;
    }

    div[data-testid="stMetric"] {
        background-color: #f1f5f9;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }

    div[data-testid="stMetricLabel"] {
        color: #475569;
    }

    div[data-testid="stMetricValue"] {
        color: #0f172a;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 3. LOAD DATA
# =========================================================

@st.cache_data
def get_flight_data():

    df = load_flights()

    # Ensure numeric columns have correct types
    numeric_columns = [
        "price",
        "time",
        "distance"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Remove rows with missing essential values
    df = df.dropna(
        subset=[
            "price",
            "distance",
            "time",
            "from",
            "to",
            "agency"
        ]
    )

    return df


try:
    df = get_flight_data()

except Exception as error:
    st.error(f"Unable to load flight dataset: {error}")
    st.stop()


# =========================================================
# 4. SIDEBAR NAVIGATION
# =========================================================

st.sidebar.title("✈️ Voyage Analytics")

st.sidebar.caption("Intelligent Travel Analytics")

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Flight Prediction",
        "Analytics"
    ]
)

st.sidebar.divider()

st.sidebar.caption(
    "Flight Price Prediction System"
)

st.sidebar.markdown(
    f"**Dataset Records:** {len(df):,}"
)


# =========================================================
# 5. DASHBOARD
# =========================================================

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">✈️ Voyage Analytics</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Your intelligent travel analytics platform.'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.header("Travel Intelligence Dashboard")

    # -----------------------------------------------------
    # DATASET FILTERS
    # -----------------------------------------------------

    st.subheader("Explore Flight Data")

    filter_col1, filter_col2 = st.columns(2)

    with filter_col1:

        selected_agencies = st.multiselect(
            "Select Flight Agency",
            options=sorted(df["agency"].unique()),
            default=sorted(df["agency"].unique())
        )

    with filter_col2:

        selected_destinations = st.multiselect(
            "Select Destination",
            options=sorted(df["to"].unique()),
            default=sorted(df["to"].unique())
        )

    filtered_df = df[
        (df["agency"].isin(selected_agencies)) &
        (df["to"].isin(selected_destinations))
    ]

    if filtered_df.empty:

        st.warning(
            "No flight records match the selected filters."
        )
        st.stop()

    # -----------------------------------------------------
    # DASHBOARD METRICS
    # -----------------------------------------------------

    st.divider()

    st.subheader("Flight Overview")

    total_flights = len(filtered_df)

    average_price = filtered_df["price"].mean()

    unique_destinations = filtered_df["to"].nunique()

    average_distance = filtered_df["distance"].mean()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Flights",
            f"{total_flights:,}"
        )

    with col2:
        st.metric(
            "Average Flight Price",
            f"{average_price:,.2f}"
        )

    with col3:
        st.metric(
            "Unique Destinations",
            f"{unique_destinations:,}"
        )

    with col4:
        st.metric(
            "Average Distance",
            f"{average_distance:,.2f}"
        )

    # -----------------------------------------------------
    # FLIGHT PRICE DISTRIBUTION
    # -----------------------------------------------------

    st.divider()

    st.subheader("Flight Price Distribution")

    fig_price = px.histogram(
        filtered_df,
        x="price",
        nbins=40,
        title="Distribution of Flight Prices",
        labels={
            "price": "Flight Price",
            "count": "Number of Flights"
        },
        color_discrete_sequence=["#2563EB"]
    )

    fig_price.update_layout(
        template="plotly_white",
        bargap=0.08,
        height=420,
        xaxis_title="Flight Price",
        yaxis_title="Number of Flights"
    )

    st.plotly_chart(
        fig_price,
        use_container_width=True
    )

    # -----------------------------------------------------
    # POPULAR DESTINATIONS
    # -----------------------------------------------------

    st.divider()

    st.subheader("Popular Destinations")

    destination_counts = (
        filtered_df["to"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    destination_counts.columns = [
        "Destination",
        "Number of Flights"
    ]

    fig_destinations = px.bar(
        destination_counts,
        x="Number of Flights",
        y="Destination",
        orientation="h",
        title="Top 10 Popular Destinations",
        color="Number of Flights",
        color_continuous_scale="Blues",
        text="Number of Flights"
    )

    fig_destinations.update_layout(
        template="plotly_white",
        height=420,
        yaxis={
            "categoryorder": "total ascending"
        },
        showlegend=False
    )

    st.plotly_chart(
        fig_destinations,
        use_container_width=True
    )

    # -----------------------------------------------------
    # AGENCY PRICE COMPARISON
    # -----------------------------------------------------

    st.divider()

    st.subheader("Flight Agency Comparison")

    agency_analysis = (
        filtered_df.groupby("agency")
        .agg(
            total_flights=("price", "count"),
            average_price=("price", "mean"),
            minimum_price=("price", "min"),
            maximum_price=("price", "max")
        )
        .reset_index()
        .round(2)
    )

    col1, col2 = st.columns(2)

    with col1:

        fig_agency = px.bar(
            agency_analysis,
            x="agency",
            y="average_price",
            color="agency",
            title="Average Flight Price by Agency",
            text_auto=".2f"
        )

        fig_agency.update_layout(
            template="plotly_white",
            showlegend=False,
            height=400
        )

        st.plotly_chart(
            fig_agency,
            use_container_width=True
        )

    with col2:

        fig_volume = px.pie(
            agency_analysis,
            names="agency",
            values="total_flights",
            title="Flight Distribution by Agency",
            hole=0.45
        )

        fig_volume.update_layout(
            template="plotly_white",
            height=400
        )

        st.plotly_chart(
            fig_volume,
            use_container_width=True
        )

    # -----------------------------------------------------
    # AGENCY DATA TABLE
    # -----------------------------------------------------

    st.subheader("Agency Performance Details")

    st.dataframe(
        agency_analysis,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# 6. FLIGHT PREDICTION
# =========================================================

elif page == "Flight Prediction":

    st.title("✈️ Flight Price Prediction")

    st.write(
        "Predict flight prices using Machine Learning."
    )

    st.divider()

    st.subheader("Prediction System")

    st.info(
        """
        The Flight Price Prediction module will allow users
        to enter flight details and receive predicted prices
        from our trained Machine Learning model.

        This module will be connected to our FastAPI backend
        in the upcoming development stages.
        """
    )

    st.markdown("### Planned Input Features")

    col1, col2 = st.columns(2)

    with col1:

        st.text_input(
            "Source",
            placeholder="Enter departure city"
        )

        st.selectbox(
            "Flight Agency",
            sorted(df["agency"].unique())
        )

        st.number_input(
            "Flight Distance",
            min_value=0.0,
            value=500.0
        )

    with col2:

        st.text_input(
            "Destination",
            placeholder="Enter destination city"
        )

        st.selectbox(
            "Flight Type",
            sorted(df["flightType"].unique())
        )

        st.number_input(
            "Travel Time",
            min_value=0.0,
            value=1.5
        )

    st.button(
        "Predict Flight Price",
        disabled=True,
        use_container_width=True
    )

    st.caption(
        "Prediction will be enabled after model training "
        "and FastAPI integration."
    )


# =========================================================
# 7. ADVANCED ANALYTICS
# =========================================================

elif page == "Analytics":

    st.title("📊 Flight Analytics")

    st.write(
        "Explore detailed insights from the flight dataset."
    )

    st.divider()

    # -----------------------------------------------------
    # PRICE STATISTICS
    # -----------------------------------------------------

    st.subheader("Flight Price Statistics")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Minimum Price",
            f"{df['price'].min():,.2f}"
        )

    with col2:

        st.metric(
            "Maximum Price",
            f"{df['price'].max():,.2f}"
        )

    with col3:

        st.metric(
            "Median Price",
            f"{df['price'].median():,.2f}"
        )

    # -----------------------------------------------------
    # DISTANCE VS PRICE
    # -----------------------------------------------------

    st.divider()

    st.subheader("Flight Distance vs Price")

    fig_distance = px.scatter(
        df.sample(
            min(5000, len(df)),
            random_state=42
        ),
        x="distance",
        y="price",
        color="agency",
        title="Relationship Between Flight Distance and Price",
        labels={
            "distance": "Flight Distance",
            "price": "Flight Price"
        },
        opacity=0.6
    )

    fig_distance.update_layout(
        template="plotly_white",
        height=450
    )

    st.plotly_chart(
        fig_distance,
        use_container_width=True
    )

    # -----------------------------------------------------
    # AGENCY STATISTICS
    # -----------------------------------------------------

    st.divider()

    st.subheader("Agency Price Analysis")

    agency_stats = (
        df.groupby("agency")
        .agg(
            total_flights=("price", "count"),
            average_price=("price", "mean"),
            minimum_price=("price", "min"),
            maximum_price=("price", "max")
        )
        .round(2)
    )

    st.dataframe(
        agency_stats,
        use_container_width=True
    )

    # -----------------------------------------------------
    # DATASET PREVIEW
    # -----------------------------------------------------

    st.divider()

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(100),
        use_container_width=True,
        hide_index=True
    )

    # -----------------------------------------------------
    # DOWNLOAD DATA
    # -----------------------------------------------------

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Flight Dataset",
        data=csv_data,
        file_name="voyage_flight_data.csv",
        mime="text/csv"
    )


# =========================================================
# 8. FOOTER
# =========================================================

st.sidebar.divider()

st.sidebar.caption(
    "Voyage Analytics | Flight Price Prediction"
)

st.sidebar.caption(
    "Powered by Python, Streamlit & Plotly"
)

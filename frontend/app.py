
import streamlit as st
from data_loader import load_flights

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Voyage Analytics",
    page_icon="✈️",
    layout="wide"
)

# -----------------------------------
# LOAD DATA
# -----------------------------------

@st.cache_data
def get_flight_data():
    return load_flights()


# -----------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------

st.sidebar.title("✈️ Voyage Analytics")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Flight Prediction",
        "Gender Classification",
        "Hotel Recommendation",
        "Analytics"
    ]
)


# -----------------------------------
# DASHBOARD PAGE
# -----------------------------------

if page == "Dashboard":

    st.title("✈️ Voyage Analytics")

    st.write(
        "Your intelligent travel analytics platform."
    )

    st.divider()

    st.header("Travel Intelligence Dashboard")

    try:
        df = get_flight_data()

        # Calculate dashboard metrics
        total_flights = len(df)

        average_price = df["price"].mean()

        total_destinations = df["to"].nunique()

        average_distance = df["distance"].mean()

        # Display metrics
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                label="Total Flights",
                value=f"{total_flights:,}"
            )

        with col2:
            st.metric(
                label="Average Flight Price",
                value=f"{average_price:,.2f}"
            )

        with col3:
            st.metric(
                label="Unique Destinations",
                value=f"{total_destinations:,}"
            )

        with col4:
            st.metric(
                label="Average Distance",
                value=f"{average_distance:,.2f}"
            )

        # -----------------------------------
        # FLIGHT PRICE DISTRIBUTION
        # -----------------------------------

        import plotly.express as px

        st.divider()

        st.subheader("Flight Price Distribution")

        fig = px.histogram(
            df,
            x="price",
            nbins=40,
            title="Distribution of Flight Prices",
            labels={
                "price": "Flight Price",
                "count": "Number of Flights"
            },
            color_discrete_sequence=["#2563EB"]
        )

        fig.update_layout(
            xaxis_title="Flight Price",
            yaxis_title="Number of Flights",
            template="plotly_white",
            bargap=0.08
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    except FileNotFoundError as error:
        st.error(str(error))

    except Exception as error:
        st.error(f"Unable to load dashboard: {error}")


# -----------------------------------
# OTHER PAGES
# -----------------------------------

elif page == "Flight Prediction":

    st.title("✈️ Flight Price Prediction")
    st.info("Flight prediction functionality will be developed soon.")


elif page == "Gender Classification":

    st.title("👤 Gender Classification")
    st.info("Gender classification functionality will be developed soon.")


elif page == "Hotel Recommendation":

    st.title("🏨 Hotel Recommendation")
    st.info("Hotel recommendation functionality will be developed soon.")


elif page == "Analytics":

    st.title("📊 Travel Analytics")
    st.info("Advanced travel analytics will be developed soon.")

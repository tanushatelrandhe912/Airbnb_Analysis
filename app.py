
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Airbnb Analytics Dashboard",
    page_icon="🏡",
    layout="wide"
)

# Dashboard styling
st.markdown("""
<style>
    .main {
        background-color: #F7F9FC;
    }

    h1, h2, h3 {
        color: #FF5A5F;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #E5E7EB;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }

    div[data-testid="stMetric"] label {
        color: #64748B;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🏡 Airbnb Market Analysis Dashboard")

st.markdown("""
Explore Airbnb listings, pricing, availability, host performance,
customer preferences, and reviews using interactive visualizations.
""")

st.divider()


# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------

st.sidebar.header("📂 Upload Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload your Airbnb CSV file",
    type=["csv"],
    help="Upload your Airbnb_Open_Data.csv file."
)

if uploaded_file is None:
    st.info("Please upload your Airbnb CSV dataset to view the dashboard.")
    st.stop()


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data(show_spinner="Loading and preparing dataset...")
def load_data(file):
    df = pd.read_csv(file, low_memory=False)

    # Standardize column names
    df.columns = df.columns.str.strip()

    # Rename original dataset columns to notebook names
    rename_columns = {
        "host id": "host_id",
        "host name": "host_name",
        "neighbourhood group": "neighbourhood_group",
        "room type": "room_type",
        "Construction year": "Construction_year",
        "service fee": "service_fee",
        "minimum nights": "minimum_nights",
        "number of reviews": "number_of_reviews",
        "last review": "last_review",
        "reviews per month": "reviews_per_month",
        "review rate number": "review_rate_number",
        "calculated host listings count":
            "calculated_host_listings_count"
    }

    df = df.rename(columns=rename_columns)

    # Clean price and service fee
    for col in ["price", "service_fee"]:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col].astype(str).str.replace(
                    r"[$,]", "", regex=True
                ),
                errors="coerce"
            )

    # Convert dates
    if "last_review" in df.columns:
        df["last_review"] = pd.to_datetime(
            df["last_review"], errors="coerce"
        )

        df["year"] = df["last_review"].dt.year
        df["Month"] = df["last_review"].dt.month

    # Convert numeric columns
    numeric_columns = [
        "price",
        "service_fee",
        "minimum_nights",
        "number_of_reviews",
        "reviews_per_month",
        "review_rate_number",
        "availability_365",
        "calculated_host_listings_count",
        "Construction_year"
    ]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            )

    # Clean categorical columns
    categorical_columns = [
        "NAME",
        "host_name",
        "host_identity_verified",
        "neighbourhood_group",
        "neighbourhood",
        "country",
        "instant_bookable",
        "cancellation_policy",
        "room_type"
    ]

    for col in categorical_columns:
        if col in df.columns:
            df[col] = df[col].fillna("Unknown").astype(str)

    # Correct neighbourhood spelling
    if "neighbourhood_group" in df.columns:
        df["neighbourhood_group"] = (
            df["neighbourhood_group"]
            .replace({
                "brookln": "Brooklyn",
                "manhatan": "Manhattan"
            })
        )

    return df


df = load_data(uploaded_file)

if df.empty:
    st.error("The uploaded dataset is empty.")
    st.stop()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.divider()
st.sidebar.header("🔎 Dashboard Filters")

filtered_df = df.copy()

if "neighbourhood_group" in df.columns:
    groups = sorted(
        df["neighbourhood_group"].dropna().unique()
    )

    selected_groups = st.sidebar.multiselect(
        "Neighbourhood Group",
        groups,
        default=groups
    )

    filtered_df = filtered_df[
        filtered_df["neighbourhood_group"].isin(
            selected_groups
        )
    ]

if "room_type" in df.columns:
    room_types = sorted(
        df["room_type"].dropna().unique()
    )

    selected_rooms = st.sidebar.multiselect(
        "Room Type",
        room_types,
        default=room_types
    )

    filtered_df = filtered_df[
        filtered_df["room_type"].isin(selected_rooms)
    ]

if "price" in filtered_df.columns:
    valid_prices = filtered_df["price"].dropna()

    if not valid_prices.empty:
        min_price = float(valid_prices.min())
        max_price = float(valid_prices.max())

        if min_price < max_price:
            price_range = st.sidebar.slider(
                "Price Range",
                min_value=min_price,
                max_value=max_price,
                value=(min_price, max_price)
            )

            filtered_df = filtered_df[
                filtered_df["price"].between(
                    price_range[0], price_range[1]
                )
            ]

if filtered_df.empty:
    st.warning("No listings match the selected filters.")
    st.stop()


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.subheader("📊 Airbnb Market Overview")

col1, col2, col3, col4, col5 = st.columns(5)

total_listings = len(filtered_df)

avg_price = (
    filtered_df["price"].mean()
    if "price" in filtered_df.columns else np.nan
)

avg_availability = (
    filtered_df["availability_365"].mean()
    if "availability_365" in filtered_df.columns else np.nan
)

total_hosts = (
    filtered_df["host_id"].nunique()
    if "host_id" in filtered_df.columns else 0
)

total_reviews = (
    filtered_df["number_of_reviews"].sum()
    if "number_of_reviews" in filtered_df.columns else 0
)

col1.metric("Total Listings", f"{total_listings:,}")
col2.metric(
    "Average Price",
    f"${avg_price:,.2f}" if pd.notna(avg_price) else "N/A"
)
col3.metric(
    "Avg. Availability",
    f"{avg_availability:.1f} days"
    if pd.notna(avg_availability) else "N/A"
)
col4.metric("Total Hosts", f"{total_hosts:,}")
col5.metric("Total Reviews", f"{total_reviews:,.0f}")

st.divider()


# --------------------------------------------------
# HELPER FUNCTION FOR PLOTLY CHARTS
# --------------------------------------------------

def style_chart(fig, height=420):
    fig.update_layout(
        template="plotly_white",
        height=height,
        margin=dict(l=20, r=20, t=60, b=30),
        title_font=dict(size=18),
        font=dict(size=13),
        hoverlabel=dict(
            bgcolor="white",
            font_size=13
        )
    )
    return fig


# --------------------------------------------------
# 1. LOCATION & LISTINGS ANALYSIS
# --------------------------------------------------

st.header("📍 Location & Listings Analysis")

col1, col2 = st.columns(2)

with col1:
    if "neighbourhood" in filtered_df.columns:

        top_neighbourhoods = (
            filtered_df["neighbourhood"]
            .value_counts()
            .nlargest(10)
            .reset_index()
        )

        top_neighbourhoods.columns = [
            "Neighbourhood", "Listings"
        ]

        fig = px.bar(
            top_neighbourhoods,
            x="Listings",
            y="Neighbourhood",
            orientation="h",
            text="Listings",
            title="Top 10 Neighbourhoods by Listings",
            color="Listings",
            color_continuous_scale="Reds"
        )

        fig.update_yaxes(autorange="reversed")
        fig.update_traces(textposition="outside")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

with col2:
    if {
        "neighbourhood_group", "room_type"
    }.issubset(filtered_df.columns):

        room_group = (
            filtered_df.groupby(
                ["neighbourhood_group", "room_type"]
            )
            .size()
            .reset_index(name="Listings")
        )

        fig = px.bar(
            room_group,
            x="neighbourhood_group",
            y="Listings",
            color="room_type",
            barmode="group",
            title="Room Types Across Neighbourhood Groups",
            color_discrete_sequence=px.colors.qualitative.Set2
        )

        fig.update_xaxes(title="Neighbourhood Group")
        fig.update_yaxes(title="Number of Listings")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# --------------------------------------------------
# 2. PRICING ANALYSIS
# --------------------------------------------------

st.header("💰 Pricing Analysis")

col1, col2 = st.columns(2)

with col1:
    if {"neighbourhood", "price"}.issubset(filtered_df.columns):

        neighbourhood_price = (
            filtered_df.groupby("neighbourhood")["price"]
            .mean()
            .nlargest(10)
            .reset_index()
        )

        fig = px.bar(
            neighbourhood_price,
            x="price",
            y="neighbourhood",
            orientation="h",
            text_auto=".2f",
            title="Top 10 Neighbourhoods by Average Price",
            color="price",
            color_continuous_scale="Oranges"
        )

        fig.update_yaxes(autorange="reversed")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

with col2:
    if {"room_type", "price"}.issubset(filtered_df.columns):

        room_price = (
            filtered_df.groupby("room_type")["price"]
            .mean()
            .reset_index()
        )

        fig = px.bar(
            room_price,
            x="room_type",
            y="price",
            text_auto=".2f",
            title="Average Price by Room Type",
            color="room_type",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )

        fig.update_yaxes(title="Average Price")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# Price distribution
if "price" in filtered_df.columns:

    price_data = filtered_df[
        filtered_df["price"].between(
            0, filtered_df["price"].quantile(0.99)
        )
    ]

    fig = px.histogram(
        price_data,
        x="price",
        nbins=50,
        title="Price Distribution (Up to 99th Percentile)",
        color_discrete_sequence=["#FF5A5F"]
    )

    fig.update_layout(
        xaxis_title="Price",
        yaxis_title="Number of Listings"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )


# --------------------------------------------------
# 3. AVAILABILITY TRENDS
# --------------------------------------------------

st.header("📅 Availability Trends")

col1, col2 = st.columns(2)

with col1:
    if {
        "year", "availability_365"
    }.issubset(filtered_df.columns):

        year_availability = (
            filtered_df.groupby("year")["availability_365"]
            .mean()
            .dropna()
            .reset_index()
        )

        fig = px.line(
            year_availability,
            x="year",
            y="availability_365",
            markers=True,
            title="Average Availability by Review Year",
            color_discrete_sequence=["#FF5A5F"]
        )

        fig.update_yaxes(title="Average Available Days")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

with col2:
    if {
        "Month", "availability_365"
    }.issubset(filtered_df.columns):

        monthly_availability = (
            filtered_df.groupby("Month")["availability_365"]
            .mean()
            .dropna()
            .reset_index()
        )

        fig = px.bar(
            monthly_availability,
            x="Month",
            y="availability_365",
            title="Average Availability by Review Month",
            color="availability_365",
            color_continuous_scale="Blues"
        )

        fig.update_xaxes(
            tickmode="array",
            tickvals=list(range(1, 13))
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# --------------------------------------------------
# 4. HOST ANALYSIS
# --------------------------------------------------

st.header("👤 Host Analysis")

col1, col2 = st.columns(2)

with col1:
    if "host_name" in filtered_df.columns:

        top_hosts = (
            filtered_df["host_name"]
            .value_counts()
            .nlargest(10)
            .reset_index()
        )

        top_hosts.columns = ["Host", "Listings"]

        fig = px.bar(
            top_hosts,
            x="Listings",
            y="Host",
            orientation="h",
            title="Top 10 Hosts by Number of Listings",
            color="Listings",
            color_continuous_scale="Reds"
        )

        fig.update_yaxes(autorange="reversed")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

with col2:
    if {
        "room_type",
        "host_identity_verified",
        "review_rate_number"
    }.issubset(filtered_df.columns):

        host_rating = (
            filtered_df.groupby(
                ["room_type", "host_identity_verified"]
            )["review_rate_number"]
            .mean()
            .reset_index()
        )

        fig = px.bar(
            host_rating,
            x="room_type",
            y="review_rate_number",
            color="host_identity_verified",
            barmode="group",
            title="Review Ratings by Room Type and Host Verification",
            color_discrete_sequence=px.colors.qualitative.Set1
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# --------------------------------------------------
# 5. CUSTOMER PREFERENCES
# --------------------------------------------------

st.header("🛏️ Customer Preferences")

col1, col2 = st.columns(2)

with col1:
    if "room_type" in filtered_df.columns:

        room_counts = (
            filtered_df["room_type"]
            .value_counts()
            .reset_index()
        )

        room_counts.columns = ["Room Type", "Listings"]

        fig = px.pie(
            room_counts,
            names="Room Type",
            values="Listings",
            hole=0.45,
            title="Popularity of Room Types",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

with col2:
    if {
        "neighbourhood", "number_of_reviews"
    }.issubset(filtered_df.columns):

        neighbourhood_reviews = (
            filtered_df.groupby("neighbourhood")[
                "number_of_reviews"
            ]
            .sum()
            .nlargest(10)
            .reset_index()
        )

        fig = px.bar(
            neighbourhood_reviews,
            x="number_of_reviews",
            y="neighbourhood",
            orientation="h",
            title="Top 10 Neighbourhoods by Total Reviews",
            color="number_of_reviews",
            color_continuous_scale="Purples"
        )

        fig.update_yaxes(autorange="reversed")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# --------------------------------------------------
# 6. ANOMALY DETECTION & OUTLIERS
# --------------------------------------------------

st.header("⚠️ Anomaly Detection & Outliers")

if "price" in filtered_df.columns:

    price_data = filtered_df["price"].dropna()

    if not price_data.empty:

        q1 = price_data.quantile(0.25)
        q3 = price_data.quantile(0.75)
        iqr = q3 - q1

        lower_limit = q1 - 1.5 * iqr
        upper_limit = q3 + 1.5 * iqr

        outliers = price_data[
            (price_data < lower_limit) |
            (price_data > upper_limit)
        ]

        col1, col2, col3 = st.columns(3)

        col1.metric("Lower IQR Limit", f"${lower_limit:,.2f}")
        col2.metric("Upper IQR Limit", f"${upper_limit:,.2f}")
        col3.metric("Price Outliers", f"{len(outliers):,}")

        fig = px.box(
            filtered_df,
            y="price",
            points=False,
            title="Price Distribution and Outliers",
            color_discrete_sequence=["#FF5A5F"]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# --------------------------------------------------
# 7. REVIEWS & RATINGS
# --------------------------------------------------

st.header("⭐ Reviews & Rating Analysis")

col1, col2 = st.columns(2)

with col1:
    if {
        "neighbourhood", "review_rate_number"
    }.issubset(filtered_df.columns):

        neighbourhood_rating = (
            filtered_df.groupby("neighbourhood")[
                "review_rate_number"
            ]
            .mean()
            .nlargest(10)
            .reset_index()
        )

        fig = px.bar(
            neighbourhood_rating,
            x="review_rate_number",
            y="neighbourhood",
            orientation="h",
            title="Top 10 Neighbourhoods by Average Rating",
            color="review_rate_number",
            color_continuous_scale="Viridis"
        )

        fig.update_yaxes(autorange="reversed")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

with col2:
    if "review_rate_number" in filtered_df.columns:

        fig = px.histogram(
            filtered_df,
            x="review_rate_number",
            nbins=10,
            title="Distribution of Review Ratings",
            color_discrete_sequence=["#636EFA"]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# --------------------------------------------------
# DATA PREVIEW
# --------------------------------------------------

st.divider()

st.header("📋 Dataset Preview")

st.caption(
    f"Showing the first 100 rows of {len(filtered_df):,} filtered listings."
)

st.dataframe(
    filtered_df.head(100),
    use_container_width=True,
    height=400
)

# Download filtered data
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Dataset",
    data=csv_data,
    file_name="airbnb_filtered_data.csv",
    mime="text/csv"
)

st.caption(
    "Airbnb Market Analysis Dashboard | Built with Streamlit and Plotly"
)

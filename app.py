
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Airbnb Market Analysis Dashboard",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 2. DASHBOARD THEME
# ============================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #121212;
    color: #F5F5F5;
}

/* Main content area */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #1C1C1C;
    border-right: 1px solid #383838;
}

/* Sidebar text */
section[data-testid="stSidebar"] label {
    color: #E0E0E0 !important;
}

/* KPI cards */
div[data-testid="stMetric"] {
    background: linear-gradient(
        135deg,
        #242424,
        #303030
    );

    padding: 22px;
    border-radius: 14px;

    border: 1px solid #444444;
    border-left: 4px solid #FF5A5F;

    box-shadow: 0px 4px 12px rgba(0,0,0,0.3);

    min-height: 125px;
}

/* KPI labels */
div[data-testid="stMetric"] label {
    color: #BDBDBD !important;
    font-size: 14px;
}

/* KPI values */
div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 28px;
    font-weight: 700;
}

/* KPI delta */
div[data-testid="stMetricDelta"] {
    color: #FF7B80 !important;
}

/* Headings */
h1, h2, h3 {
    color: #FF5A5F;
}

/* Dividers */
hr {
    border-color: #383838;
}

/* File uploader */
section[data-testid="stSidebar"] div[data-testid="stFileUploader"] {
    background-color: #292929;
    border-radius: 12px;
}

/* Dropdowns */
div[data-baseweb="select"] > div {
    background-color: #292929;
    border-color: #444444;
}

/* Dropdown text */
div[data-baseweb="select"] span {
    color: #FFFFFF;
}

/* Expander */
div[data-testid="stExpander"] {
    border: 1px solid #444444;
    border-radius: 10px;
}

/* Dataframe */
div[data-testid="stDataFrame"] {
    border: 1px solid #383838;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 3. TITLE
# ============================================================

st.title("🏡 Airbnb Market Analysis Dashboard")

st.markdown("""
Explore Airbnb listings, pricing, availability, host performance,
customer preferences, and reviews through interactive visualizations.
""")

st.divider()


# ============================================================
# 4. DATASET UPLOAD
# ============================================================

st.sidebar.header("📂 Upload Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload your Airbnb CSV file",
    type=["csv"],
    help="Upload your Airbnb dataset in CSV format."
)

if uploaded_file is None:
    st.info(
        "Please upload your Airbnb CSV dataset using the sidebar."
    )
    st.stop()


# ============================================================
# 5. LOAD AND CLEAN DATA
# ============================================================

@st.cache_data(show_spinner="Loading and preparing dataset...")
def load_data(file):

    df = pd.read_csv(
        file,
        low_memory=False
    )

    # Remove spaces from column names
    df.columns = df.columns.str.strip()

    # Standardize column names
    rename_columns = {
        "host id": "host_id",
        "host name": "host_name",
        "neighbourhood group": "neighbourhood_group",
        "neighbourhood": "neighbourhood",
        "room type": "room_type",
        "Construction year": "Construction_year",
        "service fee": "service_fee",
        "minimum nights": "minimum_nights",
        "number of reviews": "number_of_reviews",
        "last review": "last_review",
        "reviews per month": "reviews_per_month",
        "review rate number": "review_rate_number",
        "calculated host listings count":
            "calculated_host_listings_count",
        "availability 365": "availability_365"
    }

    df = df.rename(columns=rename_columns)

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
                df[col]
                .astype(str)
                .str.replace(r"[$,]", "", regex=True),
                errors="coerce"
            )

    # Convert dates
    if "last_review" in df.columns:

        df["last_review"] = pd.to_datetime(
            df["last_review"],
            errors="coerce"
        )

        df["year"] = df["last_review"].dt.year
        df["Month"] = df["last_review"].dt.month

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

            df[col] = (
                df[col]
                .fillna("Unknown")
                .astype(str)
                .str.strip()
            )

    # Standardize neighbourhood names
    if "neighbourhood_group" in df.columns:

        df["neighbourhood_group"] = (
            df["neighbourhood_group"]
            .replace({
                "brookln": "Brooklyn",
                "manhatan": "Manhattan"
            })
        )

    return df


try:

    df = load_data(uploaded_file)

except Exception as e:

    st.error(f"Error loading dataset: {e}")
    st.stop()


if df.empty:

    st.error("The uploaded dataset is empty.")
    st.stop()


# ============================================================
# 6. SIDEBAR FILTERS
# ============================================================

st.sidebar.divider()
st.sidebar.header("🔎 Dashboard Filters")

filtered_df = df.copy()


# ------------------------------------------------------------
# LOCATION FILTERS
# ------------------------------------------------------------

with st.sidebar.expander(
    "📍 Location Filters",
    expanded=False
):

    if "neighbourhood_group" in df.columns:

        groups = sorted(
            df["neighbourhood_group"].dropna().unique()
        )

        selected_groups = st.multiselect(
            "Neighbourhood Group",
            groups,
            default=groups,
            key="neighbourhood_filter"
        )

        filtered_df = filtered_df[
            filtered_df["neighbourhood_group"].isin(
                selected_groups
            )
        ]

    if "neighbourhood" in df.columns:

        neighbourhoods = sorted(
            df["neighbourhood"].dropna().unique()
        )

        selected_neighbourhoods = st.multiselect(
            "Neighbourhood",
            neighbourhoods,
            default=None,
            key="neighbourhood_name_filter"
        )

        if selected_neighbourhoods:

            filtered_df = filtered_df[
                filtered_df["neighbourhood"].isin(
                    selected_neighbourhoods
                )
            ]


# ------------------------------------------------------------
# ROOM TYPE FILTER
# ------------------------------------------------------------

with st.sidebar.expander(
    "🛏️ Room Type",
    expanded=False
):

    if "room_type" in df.columns:

        room_types = sorted(
            df["room_type"].dropna().unique()
        )

        selected_rooms = st.multiselect(
            "Select Room Type",
            room_types,
            default=room_types,
            key="room_type_filter"
        )

        filtered_df = filtered_df[
            filtered_df["room_type"].isin(
                selected_rooms
            )
        ]


# ------------------------------------------------------------
# PRICE FILTER
# ------------------------------------------------------------

with st.sidebar.expander(
    "💰 Price Filters",
    expanded=False
):

    if "price" in filtered_df.columns:

        valid_prices = filtered_df["price"].dropna()

        if not valid_prices.empty:

            min_price = float(valid_prices.min())
            max_price = float(valid_prices.max())

            if min_price < max_price:

                price_range = st.slider(
                    "Select Price Range",
                    min_value=min_price,
                    max_value=max_price,
                    value=(min_price, max_price),
                    key="price_filter"
                )

                filtered_df = filtered_df[
                    filtered_df["price"].between(
                        price_range[0],
                        price_range[1]
                    )
                ]


# ------------------------------------------------------------
# HOST FILTER
# ------------------------------------------------------------

with st.sidebar.expander(
    "👤 Host Filters",
    expanded=False
):

    if "host_identity_verified" in df.columns:

        host_status = sorted(
            df["host_identity_verified"]
            .dropna()
            .unique()
        )

        selected_host_status = st.multiselect(
            "Host Verification",
            host_status,
            default=host_status,
            key="host_verification_filter"
        )

        filtered_df = filtered_df[
            filtered_df["host_identity_verified"].isin(
                selected_host_status
            )
        ]


# ------------------------------------------------------------
# FILTER VALIDATION
# ------------------------------------------------------------

if filtered_df.empty:

    st.warning(
        "No listings match the selected filters."
    )
    st.stop()


# ============================================================
# 7. KPI CARDS
# ============================================================

st.subheader("📊 Airbnb Market Overview")

total_listings = len(filtered_df)

avg_price = (
    filtered_df["price"].mean()
    if "price" in filtered_df.columns
    else np.nan
)

avg_availability = (
    filtered_df["availability_365"].mean()
    if "availability_365" in filtered_df.columns
    else np.nan
)

total_hosts = (
    filtered_df["host_id"].nunique()
    if "host_id" in filtered_df.columns
    else 0
)

total_reviews = (
    filtered_df["number_of_reviews"].sum()
    if "number_of_reviews" in filtered_df.columns
    else 0
)

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Listings",
    f"{total_listings:,}"
)

col2.metric(
    "Average Price",
    f"${avg_price:,.2f}"
    if pd.notna(avg_price) else "N/A"
)

col3.metric(
    "Avg. Availability",
    f"{avg_availability:.1f} days"
    if pd.notna(avg_availability) else "N/A"
)

col4.metric(
    "Total Hosts",
    f"{total_hosts:,}"
)

col5.metric(
    "Total Reviews",
    f"{total_reviews:,.0f}"
)

st.divider()


# ============================================================
# 8. PLOTLY CHART STYLE
# ============================================================

def style_chart(fig, height=420):

    fig.update_layout(
        template="plotly_dark",
        height=height,

        paper_bgcolor="#121212",
        plot_bgcolor="#121212",

        font=dict(
            color="#F5F5F5",
            size=13
        ),

        title_font=dict(
            size=18,
            color="#FFFFFF"
        ),

        margin=dict(
            l=20,
            r=20,
            t=60,
            b=30
        ),

        hoverlabel=dict(
            bgcolor="#242424",
            font_color="#FFFFFF",
            font_size=13
        ),

        legend=dict(
            bgcolor="rgba(0,0,0,0)"
        )
    )

    fig.update_xaxes(
        gridcolor="#333333",
        zerolinecolor="#444444"
    )

    fig.update_yaxes(
        gridcolor="#333333",
        zerolinecolor="#444444"
    )

    return fig


# ============================================================
# 9. LOCATION & LISTINGS ANALYSIS
# ============================================================

st.header("📍 Location & Listings Analysis")

col1, col2 = st.columns(2)


# ------------------------------------------------------------
# TOP NEIGHBOURHOODS
# ------------------------------------------------------------

with col1:

    if "neighbourhood" in filtered_df.columns:

        top_neighbourhoods = (
            filtered_df["neighbourhood"]
            .value_counts()
            .nlargest(10)
            .reset_index()
        )

        top_neighbourhoods.columns = [
            "Neighbourhood",
            "Listings"
        ]

        fig = px.bar(
            top_neighbourhoods,
            x="Listings",
            y="Neighbourhood",
            orientation="h",
            text="Listings",
            title="Top 10 Neighbourhoods by Listings",
            color="Listings",
            color_continuous_scale=[
                "#66151A",
                "#FF5A5F"
            ]
        )

        fig.update_yaxes(
            autorange="reversed"
        )

        fig.update_traces(
            textposition="outside"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ------------------------------------------------------------
# ROOM TYPES BY NEIGHBOURHOOD GROUP
# ------------------------------------------------------------

with col2:

    if {
        "neighbourhood_group",
        "room_type"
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
            color_discrete_sequence=[
                "#FF5A5F",
                "#F5A623",
                "#4ECDC4",
                "#A78BFA"
            ]
        )

        fig.update_xaxes(
            title="Neighbourhood Group"
        )

        fig.update_yaxes(
            title="Number of Listings"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ============================================================
# 10. PRICING ANALYSIS
# ============================================================

st.header("💰 Pricing Analysis")

col1, col2 = st.columns(2)


# ------------------------------------------------------------
# AVERAGE PRICE BY NEIGHBOURHOOD
# ------------------------------------------------------------

with col1:

    if {
        "neighbourhood",
        "price"
    }.issubset(filtered_df.columns):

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
            color_continuous_scale=[
                "#663300",
                "#FF9F43"
            ]
        )

        fig.update_yaxes(
            autorange="reversed"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ------------------------------------------------------------
# AVERAGE PRICE BY ROOM TYPE
# ------------------------------------------------------------

with col2:

    if {
        "room_type",
        "price"
    }.issubset(filtered_df.columns):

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
            color_discrete_sequence=[
                "#FF5A5F",
                "#F5A623",
                "#4ECDC4",
                "#A78BFA"
            ]
        )

        fig.update_yaxes(
            title="Average Price"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ------------------------------------------------------------
# PRICE DISTRIBUTION
# ------------------------------------------------------------

if "price" in filtered_df.columns:

    price_data = filtered_df[
        filtered_df["price"].between(
            0,
            filtered_df["price"].quantile(0.99)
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


# ============================================================
# 11. AVAILABILITY TRENDS
# ============================================================

st.header("📅 Availability Trends")

col1, col2 = st.columns(2)


# ------------------------------------------------------------
# AVAILABILITY BY YEAR
# ------------------------------------------------------------

with col1:

    if {
        "year",
        "availability_365"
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

        fig.update_yaxes(
            title="Average Available Days"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ------------------------------------------------------------
# AVAILABILITY BY MONTH
# ------------------------------------------------------------

with col2:

    if {
        "Month",
        "availability_365"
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
            color_continuous_scale=[
                "#123B65",
                "#4EA5D9"
            ]
        )

        fig.update_xaxes(
            tickmode="array",
            tickvals=list(range(1, 13))
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ============================================================
# 12. HOST ANALYSIS
# ============================================================

st.header("👤 Host Analysis")

col1, col2 = st.columns(2)


# ------------------------------------------------------------
# TOP HOSTS
# ------------------------------------------------------------

with col1:

    if "host_name" in filtered_df.columns:

        top_hosts = (
            filtered_df["host_name"]
            .value_counts()
            .nlargest(10)
            .reset_index()
        )

        top_hosts.columns = [
            "Host",
            "Listings"
        ]

        fig = px.bar(
            top_hosts,
            x="Listings",
            y="Host",
            orientation="h",
            title="Top 10 Hosts by Number of Listings",
            color="Listings",
            color_continuous_scale=[
                "#66151A",
                "#FF5A5F"
            ]
        )

        fig.update_yaxes(
            autorange="reversed"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ------------------------------------------------------------
# HOST VERIFICATION AND RATINGS
# ------------------------------------------------------------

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
            color_discrete_sequence=[
                "#FF5A5F",
                "#4ECDC4",
                "#F5A623"
            ]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ============================================================
# 13. CUSTOMER PREFERENCES
# ============================================================

st.header("🛏️ Customer Preferences")

col1, col2 = st.columns(2)


# ------------------------------------------------------------
# ROOM TYPE POPULARITY
# ------------------------------------------------------------

with col1:

    if "room_type" in filtered_df.columns:

        room_counts = (
            filtered_df["room_type"]
            .value_counts()
            .reset_index()
        )

        room_counts.columns = [
            "Room Type",
            "Listings"
        ]

        fig = px.pie(
            room_counts,
            names="Room Type",
            values="Listings",
            hole=0.45,
            title="Popularity of Room Types",
            color_discrete_sequence=[
                "#FF5A5F",
                "#F5A623",
                "#4ECDC4",
                "#A78BFA"
            ]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ------------------------------------------------------------
# TOTAL REVIEWS BY NEIGHBOURHOOD
# ------------------------------------------------------------

with col2:

    if {
        "neighbourhood",
        "number_of_reviews"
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
            color_continuous_scale=[
                "#3B246B",
                "#A78BFA"
            ]
        )

        fig.update_yaxes(
            autorange="reversed"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ============================================================
# 14. ANOMALY DETECTION AND OUTLIERS
# ============================================================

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

        col1.metric(
            "Lower IQR Limit",
            f"${lower_limit:,.2f}"
        )

        col2.metric(
            "Upper IQR Limit",
            f"${upper_limit:,.2f}"
        )

        col3.metric(
            "Price Outliers",
            f"{len(outliers):,}"
        )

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


# ============================================================
# 15. REVIEWS AND RATINGS
# ============================================================

st.header("⭐ Reviews & Rating Analysis")

col1, col2 = st.columns(2)


# ------------------------------------------------------------
# AVERAGE RATING BY NEIGHBOURHOOD
# ------------------------------------------------------------

with col1:

    if {
        "neighbourhood",
        "review_rate_number"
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
            color_continuous_scale=[
                "#00695C",
                "#4ECDC4"
            ]
        )

        fig.update_yaxes(
            autorange="reversed"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ------------------------------------------------------------
# RATING DISTRIBUTION
# ------------------------------------------------------------

with col2:

    if "review_rate_number" in filtered_df.columns:

        fig = px.histogram(
            filtered_df,
            x="review_rate_number",
            nbins=10,
            title="Distribution of Review Ratings",
            color_discrete_sequence=["#636EFA"]
        )

        fig.update_layout(
            xaxis_title="Review Rating",
            yaxis_title="Number of Listings"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ============================================================
# 16. DATASET PREVIEW
# ============================================================

st.divider()

st.header("📋 Dataset Preview")

st.caption(
    f"Showing the first 100 rows of "
    f"{len(filtered_df):,} filtered listings."
)

st.dataframe(
    filtered_df.head(100),
    use_container_width=True,
    height=400
)


# ============================================================
# 17. DOWNLOAD FILTERED DATASET
# ============================================================

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Dataset",
    data=csv_data,
    file_name="airbnb_filtered_data.csv",
    mime="text/csv"
)


# ============================================================
# 18. FOOTER
# ============================================================

st.divider()

st.markdown("""
<div style="text-align:center; color:#888888;">

Airbnb Market Analysis Dashboard

Built with Python, Streamlit, Pandas, NumPy and Plotly.

</div>
""", unsafe_allow_html=True)

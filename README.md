# Airbnb Market Analysis Dashboard

## Project Overview

The **Airbnb Market Analysis Dashboard** is an interactive data analytics project developed using Python, Streamlit, and Plotly. The project focuses on analysing Airbnb listings, pricing patterns, neighbourhood performance, host activities, customer preferences, availability trends, and reviews.

The project includes data cleaning, data wrangling, exploratory data analysis (EDA), and interactive dashboard development. Users can upload their own Airbnb CSV dataset and explore the results through dynamic visualizations and filters.

## Project Objectives

- Analyse Airbnb listings across different neighbourhoods and room types.
- Identify pricing patterns and compare average prices.
- Explore availability trends and host performance.
- Understand customer preferences through reviews and room types.
- Identify potential pricing outliers using statistical methods.
- Develop an interactive dashboard for exploring Airbnb data.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming and data analysis |
| Pandas | Data cleaning, manipulation, and aggregation |
| NumPy | Numerical calculations and statistical operations |
| Plotly | Interactive charts and visualizations |
| Streamlit | Interactive web dashboard development |
| Jupyter Notebook | Data exploration and analysis |
| Git and GitHub | Version control and project hosting |

## Dashboard Features

### 1. Location and Listings Analysis
- Top 10 neighbourhoods by number of listings.
- Distribution of room types across neighbourhood groups.

### 2. Pricing Analysis
- Average price by neighbourhood.
- Average price by room type.
- Price distribution and comparison.

### 3. Availability Trends
- Availability analysis by review year and month.
- Comparison of average available days.

### 4. Host Analysis
- Top 10 hosts by number of listings.
- Review ratings by room type and host verification status.

### 5. Customer Preferences
- Popularity of different room types.
- Neighbourhoods with the highest number of reviews.

### 6. Anomaly Detection and Outliers
- Identification of unusual pricing values using the Interquartile Range (IQR) method.
- Box plot visualization of price distribution.

### 7. Reviews and Rating Analysis
- Average ratings across neighbourhoods.
- Distribution of review ratings.

### Additional Features
- Interactive neighbourhood, room type, and price filters.
- KPI cards displaying key market statistics.
- Dataset preview.
- Download option for filtered data.
- Interactive charts with hover details and zoom functionality.

## Project Structure

```text
Airbnb-Market-Analysis/
│
├── app.py
├── Airbnb (1).ipynb
├── requirements.txt
├── .gitignore
└── Datasets/
    └── Airbnb_Open_Data.csv
```

**Note:** The dataset is stored locally and is not included in the GitHub repository because of its large file size.

## Installation and Setup Guidelines

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

Navigate to the project folder:

```bash
cd Airbnb-Market-Analysis
```

### Step 2: Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
streamlit run app.py
```

### Step 5: Upload the Dataset

1. Open the dashboard in your browser.
2. Click the file upload button in the sidebar.
3. Select your Airbnb CSV dataset.
4. Wait for the dataset to load.
5. Explore the dashboard using the available filters and charts.

## Dataset Guidelines

The application requires an Airbnb dataset in CSV format.

The dataset used during development is approximately 35 MB and is intentionally excluded from GitHub.

To use the dashboard:

- Obtain the Airbnb dataset separately.
- Keep the CSV file on your local computer.
- Upload the file through the Streamlit dashboard.
- Ensure that the dataset contains the columns required by the analysis.

The application supports the dataset column names used in the original analysis, including `price`, `room_type`, `neighbourhood`, `neighbourhood_group`, `availability_365`, `number_of_reviews`, and `review_rate_number`.

## GitHub Guidelines

To prevent large datasets from being uploaded, add the following to your `.gitignore` file:

```gitignore
Datasets/
*.csv
venv/
.venv/
__pycache__/
*.pyc
.streamlit/secrets.toml
```

Only upload the application code, notebook, requirements file, README, and other relevant project documentation.

## Expected Outcome

The project provides an interactive and user-friendly dashboard for exploring Airbnb market data. It helps users understand listing distribution, pricing differences, availability, host performance, customer preferences, and review patterns through visual analytics.

This project demonstrates practical skills in Python programming, data preprocessing, exploratory data analysis, statistical analysis, interactive visualization, and Streamlit application development.

---

**Developed as a data analytics project using Python, Streamlit, and Plotly.**

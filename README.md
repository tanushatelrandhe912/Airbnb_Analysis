# 🏡 Airbnb Market Analysis Dashboard

### 📊 Interactive Data Analytics | Python | Streamlit | Plotly

An interactive dashboard for analysing Airbnb listings, pricing patterns, neighbourhood performance, host activities, customer preferences, availability trends, and reviews.

This project uses Python for data cleaning and analysis, Plotly for interactive visualizations, and Streamlit to build a user-friendly dashboard where users can upload their own Airbnb dataset and explore insights dynamically.

---

## 📌 Project Overview

The Airbnb Market Analysis Dashboard is a data analytics project developed to explore and understand Airbnb listing data.

The project involves data preprocessing, data cleaning, exploratory data analysis (EDA), statistical analysis, and interactive dashboard development.

The dashboard allows users to upload an Airbnb CSV dataset, apply filters, visualize important market trends, identify pricing outliers, and download filtered data.

The dataset used during development is approximately **35 MB** and is kept outside the GitHub repository to avoid uploading large files.

---

## 🎯 Project Objectives

- Analyse Airbnb listings across different neighbourhoods.
- Understand pricing patterns across locations and room types.
- Explore availability and review trends.
- Analyse host performance and verification status.
- Identify customer preferences using room types and reviews.
- Detect unusual pricing values using statistical methods.
- Develop an interactive dashboard for exploring Airbnb data.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| 🐍 Python | Programming and data analysis |
| 🐼 Pandas | Data cleaning, manipulation, and aggregation |
| 🔢 NumPy | Numerical calculations and statistical analysis |
| 📈 Plotly | Interactive charts and visualizations |
| 🎨 Streamlit | Interactive web dashboard development |
| 📓 Jupyter Notebook | Data exploration and EDA |
| 🔧 Git | Version control |
| 🐙 GitHub | Project hosting and documentation |

---

## ✨ Dashboard Features

### 📍 1. Location & Listings Analysis
- Top 10 neighbourhoods by number of listings.
- Room type distribution across neighbourhood groups.
- Interactive location filters.

### 💰 2. Pricing Analysis
- Average price by neighbourhood.
- Average price by room type.
- Price distribution using histograms.
- Interactive price range filter.

### 📅 3. Availability Trends
- Average availability by review year.
- Average availability by review month.
- Analysis using the `availability_365` column.

### 👤 4. Host Analysis
- Top 10 hosts by number of listings.
- Review ratings by room type.
- Comparison of verified and unverified hosts.

### 🛏️ 5. Customer Preferences
- Popularity of different room types.
- Neighbourhoods with the highest number of reviews.

### ⚠️ 6. Anomaly Detection & Outliers
- Identification of unusual prices using the Interquartile Range (IQR) method.
- Calculation of lower and upper IQR limits.
- Price outlier count.
- Box plot visualization.

### ⭐ 7. Reviews & Rating Analysis
- Average review ratings by neighbourhood.
- Distribution of review ratings.

### 📊 Additional Dashboard Features
- Dark-themed dashboard with charcoal KPI cards and red accents.
- Interactive Plotly charts with hover information and zoom functionality.
- Collapsible sidebar filters.
- KPI cards displaying important market statistics.
- Dataset preview.
- Download option for filtered data.
- CSV upload functionality.

---

## 📂 Project Structure

```text
Airbnb-Market-Analysis/
│
├── app.py
│   └── Streamlit dashboard application
│
├── Airbnb (1).ipynb
│   └── Data cleaning, EDA and analysis
│
├── requirements.txt
│   └── Required Python libraries
│
├── .gitignore
│   └── Files excluded from GitHub
│
├── README.md
│   └── Project documentation
│
└── Datasets/
    └── Airbnb_Open_Data.csv
        └── Local dataset (not uploaded to GitHub)
```

**Note:** The dataset is stored locally and is not included in the GitHub repository because of its large file size.

---

## 🚀 Installation & Setup Guidelines

Follow these steps to run the dashboard on your local computer.

### Step 1: Clone the Repository

Open your terminal or command prompt and run:

```bash
git clone <your-github-repository-url>
```

Navigate to the project directory:

```bash
cd Airbnb-Market-Analysis
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Required Libraries

Install the dependencies using the requirements file:

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your web browser.

### Step 5: Upload the Dataset

1. Open the dashboard in your browser.
2. Locate the **Upload Dataset** section in the sidebar.
3. Click the file upload button.
4. Select your Airbnb CSV dataset.
5. Wait for the dataset to load and the dashboard to appear.
6. Explore the charts and insights using the available filters.

---

## 📊 Dataset Guidelines

The application requires an Airbnb dataset in CSV format.

The dataset used during development is approximately 35 MB.

### Dataset Requirements

The application uses the following columns for its analysis:

| Column | Description |
|---|---|
| `price` | Listing price |
| `room_type` | Type of accommodation |
| `neighbourhood` | Neighbourhood name |
| `neighbourhood_group` | Neighbourhood group |
| `host_id` | Unique host identifier |
| `host_name` | Host name |
| `host_identity_verified` | Host verification status |
| `availability_365` | Available days in a year |
| `number_of_reviews` | Number of reviews |
| `review_rate_number` | Review rating |

The application also uses `last_review` to derive review year and month.

The dataset should contain the columns required by the corresponding dashboard visualizations.

### How to Use Your Own Dataset

- Obtain the Airbnb dataset separately.
- Keep the CSV file on your local computer.
- Upload the file through the Streamlit dashboard.
- Ensure that the column names and data types are compatible with the application.

---

## 🔐 GitHub Guidelines — Excluding the Dataset

The large CSV dataset is intentionally excluded from GitHub.

Create a `.gitignore` file in the project directory and add:

```gitignore
# Large datasets
Datasets/
*.csv

# Python virtual environments
venv/
.venv/

# Python cache files
__pycache__/
*.pyc

# Streamlit secrets
.streamlit/secrets.toml
```

This helps prevent large dataset files and unnecessary development files from being uploaded.

Only upload the application code, notebook, requirements file, and project documentation.

---

## 📦 Requirements

Create a `requirements.txt` file containing:

```text
streamlit
pandas
numpy
plotly
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## 🔍 Data Analysis Workflow

The project follows these major steps:

1. **Data Collection:** Load the Airbnb dataset through the CSV upload interface.
2. **Data Cleaning:** Handle missing values, standardize column names, and convert data types.
3. **Data Wrangling:** Prepare the dataset for analysis and visualization.
4. **Exploratory Data Analysis:** Explore listing distribution, pricing, availability, and reviews.
5. **Statistical Analysis:** Identify price outliers using the IQR method.
6. **Visualization:** Develop interactive Plotly charts.
7. **Dashboard Development:** Build the Streamlit application with KPI cards, filters, and charts.
8. **Data Export:** Allow users to download the filtered dataset.

---

## 💡 Key Learning Outcomes

Through this project, I gained practical experience in:

- Python programming and data manipulation.
- Data cleaning and preprocessing.
- Exploratory data analysis (EDA).
- Statistical analysis and outlier detection.
- Interactive data visualization using Plotly.
- Streamlit dashboard development.
- File upload and data handling in web applications.
- Git and GitHub repository management.

---

## 🎯 Expected Outcome

The Airbnb Market Analysis Dashboard provides an interactive platform for exploring Airbnb market data.

It helps users understand listing distribution, pricing patterns, availability, host performance, customer preferences, and review trends through clear visualizations.

The project demonstrates the practical application of Python, data analytics, statistical methods, and interactive dashboard development.

---

## 👨‍💻 Author

**Developed as a Data Analytics Project**

### Built with ❤️ using Python, Streamlit, and Plotly.


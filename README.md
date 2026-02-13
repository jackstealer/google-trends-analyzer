# 📊 Google Search Analysis using Python and Google Trends API

A comprehensive, beginner-friendly Python project that extracts search trend data from Google Trends using the `pytrends` library and performs complete Exploratory Data Analysis (EDA) with professional visualizations.

## 🎯 Project Overview

This project allows you to:
- Fetch real-time search trend data from Google Trends
- Analyze search interest over time for any keyword(s)
- Discover related queries and topics
- Visualize regional interest across countries
- Perform statistical analysis and trend forecasting
- Export data and visualizations for reporting

## ✨ Features

### Core Features
- ✅ Interactive command-line interface
- ✅ Multi-keyword comparison support
- ✅ Customizable timeframes (1 month to 5+ years)
- ✅ Regional filtering (worldwide or specific countries)
- ✅ Comprehensive data cleaning and preprocessing
- ✅ Statistical analysis (mean, median, peak detection, growth rate)
- ✅ Moving averages (7-day and 30-day)
- ✅ Professional visualizations with matplotlib and seaborn
- ✅ CSV data export
- ✅ PNG visualization export

### Bonus Features
- 🎁 Simple linear regression forecasting
- 🎁 Correlation heatmap for multiple keywords
- 🎁 Related queries and topics analysis
- 🎁 Regional interest breakdown

## 📂 Project Structure

```
Google_Search_Analysis/
│
├── data/                          # Data storage directory
│   ├── cleaned_data.csv          # Cleaned trend data
│   └── regional_interest.csv     # Regional breakdown data
│
├── outputs/                       # Visualization outputs
│   ├── trend_plot.png            # Main trend line chart
│   ├── moving_average_plot.png   # Trend with moving averages
│   ├── region_plot_*.png         # Regional interest charts
│   ├── related_queries_*.png     # Related queries charts
│   ├── correlation_heatmap.png   # Keyword correlation (multi-keyword)
│   └── forecast_*.png            # Forecast visualizations
│
├── main.py                        # Main application script
├── requirements.txt               # Python dependencies
└── README.md                      # Project documentation
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Internet connection (for API access)

### Step 1: Clone or Download the Project
```bash
# If using git
git clone <repository-url>
cd Google_Search_Analysis

# Or simply download and extract the ZIP file
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Verify Installation (Optional)
```bash
python quick_test.py
```

### Dependencies Installed:
- `pytrends` - Google Trends API wrapper
- `pandas` - Data manipulation and analysis
- `numpy` - Numerical computing
- `matplotlib` - Data visualization
- `seaborn` - Statistical data visualization
- `scikit-learn` - Machine learning (for forecasting)

## 💻 How to Run

### Basic Usage
```bash
python main.py
```

### Interactive Prompts
The program will guide you through:

1. **Enter Keywords**
   ```
   Example: Artificial Intelligence
   Example (multiple): Python, Java, JavaScript
   ```

2. **Select Timeframe**
   - `today 1-m` - Last month
   - `today 3-m` - Last 3 months
   - `today 12-m` - Last year (default)
   - `today 5-y` - Last 5 years
   - `all` - Since 2004

3. **Select Region**
   - Leave empty for worldwide
   - `US` - United States
   - `IN` - India
   - `GB` - United Kingdom
   - `CA` - Canada
   - etc.

4. **Optional Forecasting**
   - Choose whether to generate a forecast
   - Specify number of days to predict

## 📊 Sample Outputs

### Example Analysis for "Artificial Intelligence"

#### Console Output:
```
📊 EXPLORATORY DATA ANALYSIS
============================================================

🔍 Analysis for: 'Artificial Intelligence'
------------------------------------------------------------
   📈 Mean Interest: 67.45
   📊 Median Interest: 68.00
   📉 Min Interest: 45.00
   📈 Max Interest: 100.00
   📏 Std Deviation: 12.34
   🏆 Peak Date: 2024-11-15 (Interest: 100)
   📊 Overall Growth Rate: 23.45%
```

#### Generated Files:
- `data/cleaned_data.csv` - Time series data with dates and interest values
- `data/regional_interest.csv` - Interest by country
- `outputs/trend_plot.png` - Line chart showing trend over time
- `outputs/moving_average_plot.png` - Trend with 7-day and 30-day moving averages
- `outputs/region_plot_Artificial_Intelligence.png` - Top 15 countries by interest
- `outputs/related_queries_Artificial_Intelligence.png` - Top 10 related search queries
- `outputs/forecast_Artificial_Intelligence.png` - 30-day forecast (if enabled)

## 🔍 Example Keywords to Test

Try these popular keywords:
- `Artificial Intelligence`
- `Python programming`
- `Machine Learning`
- `Cryptocurrency`
- `Climate Change`
- `IPL` (for India region)
- `ChatGPT`
- `Electric Vehicles`

Compare multiple keywords:
- `Python, Java, JavaScript`
- `iPhone, Samsung, Google Pixel`
- `Netflix, Disney Plus, Amazon Prime`

## 📈 Understanding the Analysis

### 1. Interest Over Time
- Values range from 0-100 (100 = peak popularity)
- Shows how search interest changes over time
- Helps identify trends, seasonality, and events

### 2. Moving Averages
- **7-Day MA**: Short-term trend smoothing
- **30-Day MA**: Long-term trend identification
- Helps filter out noise and see overall direction

### 3. Regional Interest
- Shows which countries have the highest search interest
- Values are relative (100 = highest interest region)
- Useful for geographic targeting

### 4. Related Queries
- Shows what else people search for
- "Top" queries = most popular
- "Rising" queries = fastest growing

### 5. Growth Rate
- Percentage change from start to end of period
- Positive = increasing interest
- Negative = declining interest

## 🎓 Code Explanation

### Main Components

#### 1. GoogleTrendsAnalyzer Class
The core class that handles all functionality:

```python
class GoogleTrendsAnalyzer:
    def __init__(self):
        # Initializes API connection and creates directories
    
    def get_user_input(self):
        # Collects search parameters from user
    
    def fetch_data(self, keywords, timeframe, geo):
        # Retrieves data from Google Trends API
    
    def clean_data(self):
        # Cleans and preprocesses the data
    
    def perform_eda(self):
        # Performs statistical analysis
    
    def create_visualizations(self):
        # Generates all charts and graphs
    
    def simple_forecast(self, keyword, days):
        # Creates linear regression forecast
    
    def run_analysis(self):
        # Orchestrates the entire pipeline
```

#### 2. Key Functions Explained

**fetch_data()**: Uses pytrends to get:
- Interest over time (time series data)
- Related queries (what people also search)
- Related topics (broader topic connections)
- Regional interest (geographic breakdown)

**clean_data()**: Performs:
- Removes partial data flags
- Converts dates to datetime format
- Fills missing values with 0
- Detects outliers using IQR method

**perform_eda()**: Calculates:
- Descriptive statistics (mean, median, std)
- Peak search dates
- Moving averages (7-day, 30-day)
- Growth rates

**create_visualizations()**: Generates:
- Line charts with proper labels and legends
- Bar charts for regional and query data
- Heatmaps for keyword correlations
- High-resolution PNG exports (300 DPI)

**simple_forecast()**: Uses:
- Scikit-learn's LinearRegression
- Historical data to predict future trends
- R² score to measure prediction accuracy

## 🔧 Customization

### Modify Timeframes
Edit the timeframe options in `get_user_input()`:
```python
timeframe = "today 24-m"  # Last 2 years
timeframe = "2023-01-01 2024-12-31"  # Specific date range
```

### Change Visualization Style
Modify the style settings at the top of `main.py`:
```python
sns.set_style("darkgrid")  # Try: white, dark, whitegrid, darkgrid, ticks
plt.rcParams['figure.figsize'] = (16, 8)  # Larger figures
```

### Add More Statistics
Extend the `perform_eda()` method:
```python
# Add skewness
print(f"   📊 Skewness: {df[keyword].skew():.2f}")

# Add kurtosis
print(f"   📊 Kurtosis: {df[keyword].kurtosis():.2f}")
```

## 🐛 Troubleshooting

### Common Issues

**Issue**: `TooManyRequestsError`
- **Solution**: Google Trends has rate limits. Wait a few minutes and try again.

**Issue**: `No data available`
- **Solution**: Try a different keyword, timeframe, or region. Some combinations have no data.

**Issue**: `Module not found`
- **Solution**: Ensure all dependencies are installed: `pip install -r requirements.txt`

**Issue**: Visualizations not saving
- **Solution**: Check that `outputs/` directory exists and you have write permissions.

## 🚀 Future Improvements

Potential enhancements:
- 📱 Interactive dashboard using Streamlit or Dash
- 🤖 Advanced forecasting with Prophet or ARIMA
- 📧 Email reports with automated scheduling
- 🌐 Web scraping for additional context
- 📊 Sentiment analysis integration
- 💾 Database storage (SQLite/PostgreSQL)
- 🔄 Real-time monitoring and alerts
- 📱 Mobile app integration
- 🎨 Interactive Plotly visualizations
- 🤝 Multi-user support with authentication

## 📝 License

This project is open-source and available for educational purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📧 Contact

For questions or feedback, please open an issue in the repository.

## 🙏 Acknowledgments

- Google Trends for providing the data API
- pytrends library maintainers
- Python data science community

---

**Happy Analyzing! 📊🚀**

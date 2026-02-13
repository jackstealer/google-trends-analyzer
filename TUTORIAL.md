# 📚 Complete Tutorial: Understanding the Code

This tutorial explains how each part of the Google Trends Analyzer works, perfect for beginners learning Python data analysis.

## 🏗️ Project Architecture

```
GoogleTrendsAnalyzer (Class)
    ├── __init__()           → Setup & initialization
    ├── get_user_input()     → Collect search parameters
    ├── fetch_data()         → Get data from Google Trends
    ├── clean_data()         → Preprocess the data
    ├── save_data()          → Export to CSV
    ├── perform_eda()        → Statistical analysis
    ├── create_visualizations() → Generate charts
    ├── simple_forecast()    → Predict future trends
    └── run_analysis()       → Orchestrate everything
```

## 📖 Step-by-Step Code Explanation

### Step 1: Imports and Setup

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pytrends.request import TrendReq
```

**What each library does:**
- `pandas`: Data manipulation (like Excel in Python)
- `numpy`: Numerical operations and arrays
- `matplotlib`: Create static visualizations
- `seaborn`: Beautiful statistical graphics
- `pytrends`: Connect to Google Trends API

### Step 2: Class Initialization

```python
def __init__(self):
    self.pytrends = TrendReq(hl='en-US', tz=360)
    os.makedirs('data', exist_ok=True)
    os.makedirs('outputs', exist_ok=True)
```

**What happens:**
1. Creates connection to Google Trends API
2. Sets language to English (US)
3. Sets timezone offset
4. Creates folders for data and outputs
5. `exist_ok=True` prevents errors if folders already exist

### Step 3: Fetching Data

```python
self.pytrends.build_payload(keywords, cat=0, timeframe=timeframe, geo=geo, gprop='')
self.interest_over_time_df = self.pytrends.interest_over_time()
```

**Parameters explained:**
- `keywords`: List of search terms
- `cat=0`: Category (0 = all categories)
- `timeframe`: Date range (e.g., "today 12-m")
- `geo`: Country code (empty = worldwide)
- `gprop`: Property (empty = web search)

**Data retrieved:**
- Interest over time (time series)
- Related queries (what else people search)
- Related topics (broader connections)
- Regional interest (by country)

### Step 4: Data Cleaning

```python
# Remove partial data flag
if 'isPartial' in self.interest_over_time_df.columns:
    self.interest_over_time_df = self.interest_over_time_df.drop('isPartial', axis=1)

# Convert to datetime
self.interest_over_time_df['date'] = pd.to_datetime(self.interest_over_time_df['date'])

# Fill missing values
self.interest_over_time_df = self.interest_over_time_df.fillna(0)
```

**Why we clean:**
- Remove unnecessary columns
- Ensure dates are in proper format
- Handle missing data (replace with 0)
- Detect outliers using IQR method

**IQR (Interquartile Range) Method:**
```python
Q1 = df[col].quantile(0.25)  # 25th percentile
Q3 = df[col].quantile(0.75)  # 75th percentile
IQR = Q3 - Q1
outliers = (df[col] < (Q1 - 1.5 * IQR)) | (df[col] > (Q3 + 1.5 * IQR))
```

### Step 5: Exploratory Data Analysis (EDA)

#### Basic Statistics
```python
mean = df[keyword].mean()      # Average interest
median = df[keyword].median()  # Middle value
std = df[keyword].std()        # Spread of data
min_val = df[keyword].min()    # Lowest interest
max_val = df[keyword].max()    # Highest interest
```

#### Peak Detection
```python
peak_idx = df[keyword].idxmax()           # Index of maximum value
peak_date = df.loc[peak_idx, 'date']      # Date of peak
peak_value = df.loc[peak_idx, keyword]    # Peak interest value
```

#### Moving Averages
```python
# 7-day moving average (short-term trend)
df['MA7'] = df[keyword].rolling(window=7, min_periods=1).mean()

# 30-day moving average (long-term trend)
df['MA30'] = df[keyword].rolling(window=30, min_periods=1).mean()
```

**Why moving averages?**
- Smooth out daily fluctuations
- Identify overall trend direction
- Filter noise from data

#### Growth Rate Calculation
```python
first_value = df[keyword].iloc[0]   # First data point
last_value = df[keyword].iloc[-1]   # Last data point
growth_rate = ((last_value - first_value) / first_value) * 100
```

**Interpretation:**
- Positive = increasing interest
- Negative = declining interest
- 0 = stable interest

### Step 6: Visualizations

#### Line Chart
```python
plt.figure(figsize=(14, 7))
plt.plot(df['date'], df[keyword], marker='o', linewidth=2, label=keyword)
plt.title('Interest Over Time', fontsize=16, fontweight='bold')
plt.xlabel('Date', fontsize=12)
plt.ylabel('Search Interest (0-100)', fontsize=12)
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('outputs/trend_plot.png', dpi=300, bbox_inches='tight')
```

**Key parameters:**
- `figsize=(14, 7)`: Width x Height in inches
- `marker='o'`: Circle markers at data points
- `linewidth=2`: Thickness of line
- `dpi=300`: High resolution (300 dots per inch)
- `bbox_inches='tight'`: Remove extra whitespace

#### Bar Chart (Horizontal)
```python
plt.barh(range(len(data)), data.values, color=colors)
plt.yticks(range(len(data)), data.index)
plt.gca().invert_yaxis()  # Highest at top
```

**Why horizontal bars?**
- Better for long country names
- Easier to read labels
- More professional appearance

#### Heatmap (Correlation)
```python
correlation_data = df[keywords].corr()
sns.heatmap(correlation_data, annot=True, cmap='coolwarm', center=0)
```

**Correlation values:**
- 1.0 = Perfect positive correlation
- 0.0 = No correlation
- -1.0 = Perfect negative correlation

### Step 7: Forecasting

```python
from sklearn.linear_model import LinearRegression

# Prepare data
X = df[['days_since_start']].values  # Independent variable
y = df[keyword].values                # Dependent variable

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict future
future_days = np.array([[last_day + i] for i in range(1, days + 1)])
predictions = model.predict(future_days)
```

**How it works:**
1. Convert dates to numbers (days since start)
2. Find best-fit line through historical data
3. Extend line into future
4. Convert back to predictions

**Limitations:**
- Assumes linear trend continues
- Doesn't account for seasonality
- Simple model for demonstration

**Better alternatives:**
- ARIMA (AutoRegressive Integrated Moving Average)
- Prophet (Facebook's forecasting tool)
- LSTM (Long Short-Term Memory neural networks)

## 🎨 Visualization Best Practices

### 1. Always Include:
- Title (what the chart shows)
- Axis labels (what each axis represents)
- Legend (if multiple series)
- Grid (helps read values)

### 2. Color Choices:
```python
# Sequential (for single variable)
colors = sns.color_palette("viridis", n)

# Diverging (for correlations)
colors = sns.color_palette("coolwarm", n)

# Qualitative (for categories)
colors = sns.color_palette("Set2", n)
```

### 3. Figure Size:
```python
# Standard
plt.figure(figsize=(12, 6))

# Wide (for time series)
plt.figure(figsize=(14, 7))

# Tall (for many categories)
plt.figure(figsize=(12, 10))
```

## 📊 Understanding Google Trends Data

### Interest Score (0-100)
- 100 = Peak popularity for the time range
- 50 = Half as popular as the peak
- 0 = Less than 1% of peak popularity

**Important:** Scores are relative, not absolute!

### Timeframes
- `today 1-m`: Hourly data for last month
- `today 3-m`: Daily data for last 3 months
- `today 12-m`: Daily data for last year
- `today 5-y`: Weekly data for last 5 years
- `all`: Monthly data since 2004

### Regional Interest
- Normalized by location
- 100 = Location with highest search interest
- Relative to total searches in that location

## 🔧 Common Customizations

### Change Color Scheme
```python
# In main.py, modify:
sns.set_style("darkgrid")  # Options: white, dark, whitegrid, darkgrid, ticks
sns.set_palette("husl")    # Options: husl, Set2, Paired, etc.
```

### Adjust Figure Size
```python
# At the top of main.py:
plt.rcParams['figure.figsize'] = (16, 8)  # Larger figures
```

### Add More Statistics
```python
# In perform_eda():
print(f"   Skewness: {df[keyword].skew():.2f}")
print(f"   Kurtosis: {df[keyword].kurtosis():.2f}")
print(f"   Variance: {df[keyword].var():.2f}")
```

### Export Different Formats
```python
# Save as different formats:
plt.savefig('output.png', dpi=300)   # PNG (default)
plt.savefig('output.pdf')            # PDF (vector)
plt.savefig('output.svg')            # SVG (vector)
plt.savefig('output.jpg', dpi=300)   # JPEG
```

## 🐛 Debugging Tips

### Problem: No data returned
```python
# Check if dataframe is empty
if df.empty:
    print("No data available")
    # Try different keyword or timeframe
```

### Problem: Rate limit error
```python
# Add delay between requests
import time
time.sleep(2)  # Wait 2 seconds
```

### Problem: Visualization not showing
```python
# Make sure to call:
plt.show()  # Display in window
# OR
plt.savefig('file.png')  # Save to file
plt.close()  # Close figure
```

## 📈 Advanced Analysis Ideas

### 1. Seasonality Detection
```python
# Extract month from date
df['month'] = df['date'].dt.month

# Group by month
monthly_avg = df.groupby('month')[keyword].mean()
```

### 2. Trend Decomposition
```python
from statsmodels.tsa.seasonal import seasonal_decompose

result = seasonal_decompose(df[keyword], model='additive', period=30)
result.plot()
```

### 3. Anomaly Detection
```python
# Z-score method
from scipy import stats

z_scores = np.abs(stats.zscore(df[keyword]))
anomalies = df[z_scores > 3]  # Points > 3 standard deviations
```

### 4. Comparative Analysis
```python
# Compare multiple keywords
for keyword in keywords:
    print(f"{keyword}: {df[keyword].mean():.2f}")
```

## 🎓 Learning Resources

### Python Basics
- [Python.org Tutorial](https://docs.python.org/3/tutorial/)
- [Real Python](https://realpython.com/)

### Data Analysis
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [NumPy Tutorial](https://numpy.org/doc/stable/user/quickstart.html)

### Visualization
- [Matplotlib Gallery](https://matplotlib.org/stable/gallery/index.html)
- [Seaborn Tutorial](https://seaborn.pydata.org/tutorial.html)

### Google Trends
- [pytrends Documentation](https://pypi.org/project/pytrends/)
- [Google Trends Help](https://support.google.com/trends/)

## 💡 Project Extension Ideas

1. **Email Reports**: Send automated trend reports
2. **Database Storage**: Store historical data in SQLite
3. **API Endpoint**: Create REST API with Flask
4. **Scheduled Analysis**: Run daily with cron/Task Scheduler
5. **Comparison Tool**: Compare brands, products, or topics
6. **Alert System**: Notify when trends spike
7. **Social Media Integration**: Cross-reference with Twitter trends
8. **Export to PowerPoint**: Automated presentation generation

## 🎯 Key Takeaways

1. **Data Collection**: Use APIs to get real-world data
2. **Data Cleaning**: Always preprocess before analysis
3. **EDA**: Understand data before modeling
4. **Visualization**: Make insights clear and actionable
5. **Documentation**: Comment code for future reference
6. **Error Handling**: Anticipate and handle failures gracefully

## 🚀 Next Steps

1. Run the examples in `example_usage.py`
2. Try different keywords and timeframes
3. Modify visualizations to your preference
4. Add your own analysis functions
5. Share your findings!

---

**Happy Learning! 📚✨**

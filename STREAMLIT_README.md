# 🚀 Google Trends Analyzer - Streamlit Dashboard

A comprehensive, interactive web application for analyzing Google Trends data with real-time visualizations and insights.

## ✨ Features

### 📊 Core Features
- **Interactive Dashboard** - Beautiful, responsive web interface
- **Real-time Data Fetching** - Get latest trends from Google
- **Multiple Visualizations** - Line charts, bar charts, heatmaps, and more
- **Statistical Analysis** - Comprehensive metrics and insights
- **Regional Breakdown** - Geographic analysis by country
- **Related Queries** - Discover trending related searches
- **Trend Forecasting** - Predict future search interest
- **Data Export** - Download CSV files and reports

### 🎨 Advanced Features
- **Multi-keyword Comparison** - Compare up to 5 keywords
- **Correlation Analysis** - See how keywords relate
- **Moving Averages** - 7-day and 30-day trend smoothing
- **Distribution Analysis** - Histograms and box plots
- **Analysis History** - Track your previous searches
- **Caching** - Fast performance with data caching
- **Responsive Design** - Works on desktop and mobile

## 🚀 Quick Start

### Installation

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the App**
   ```bash
   streamlit run app.py
   ```

3. **Open Browser**
   - The app will automatically open at `http://localhost:8501`
   - Or manually navigate to the URL shown in terminal

### First Analysis

1. Enter a keyword (e.g., "Artificial Intelligence")
2. Select timeframe (e.g., "Last Year")
3. Choose region (e.g., "Worldwide")
4. Click "🚀 Fetch Data"
5. Explore the tabs!

## 📖 User Guide

### Sidebar Controls

**Keywords**
- Enter one or more keywords separated by commas
- Example: `Python, JavaScript, Java`
- Maximum 5 keywords for comparison

**Timeframe Options**
- Last Hour - Real-time trends
- Last Day - Daily patterns
- Last Month - Short-term trends
- Last Year - Annual trends
- Last 5 Years - Long-term analysis
- Since 2004 - Historical data

**Region Options**
- Worldwide - Global trends
- Country-specific - US, IN, GB, CA, etc.
- 10+ countries available

### Dashboard Tabs

#### 📈 Overview
- Main trend visualization
- Moving average analysis (single keyword)
- Correlation heatmap (multiple keywords)
- Raw data preview

#### 📊 Statistics
- Key metrics (mean, median, max, min)
- Growth rate calculation
- Peak date detection
- Distribution histograms
- Box plots for outlier detection

#### 🌍 Regional
- Top countries by search interest
- Interactive country selection
- Adjustable top N countries
- Regional data table

#### 🔗 Related
- Top related queries
- Rising queries (fastest growing)
- Side-by-side comparison
- Discover new keywords

#### 🔮 Forecast
- Linear regression forecasting
- Adjustable forecast period (7-90 days)
- R² score for accuracy
- Visual prediction chart

#### 💾 Export
- Download CSV files
- Interest over time data
- Regional breakdown data
- Analysis summary
- Copy-paste friendly format

## 💡 Tips & Best Practices

### Getting Better Results

1. **Use Popular Keywords**
   - Start with well-known terms
   - Check spelling carefully
   - Try variations if no data

2. **Choose Appropriate Timeframe**
   - Recent events: Last Month
   - Seasonal trends: Last Year
   - Long-term patterns: Last 5 Years

3. **Compare Related Keywords**
   - Brands: `iPhone, Samsung, Google Pixel`
   - Technologies: `React, Vue, Angular`
   - Competitors: `Netflix, Disney Plus, Hulu`

4. **Regional Analysis**
   - Start with Worldwide
   - Then drill down to specific countries
   - Compare regions for same keyword

### Avoiding Rate Limits

- Wait 1-2 minutes between requests
- Use caching (automatic in app)
- Don't refresh too frequently
- Be patient with data fetching

### Interpreting Results

**Interest Score (0-100)**
- 100 = Peak popularity in timeframe
- 50 = Half as popular as peak
- 0 = Less than 1% of peak

**Growth Rate**
- Positive = Increasing interest
- Negative = Declining interest
- Large changes = Significant shifts

**R² Score (Forecasting)**
- > 0.7 = Good fit
- 0.4-0.7 = Moderate fit
- < 0.4 = Poor fit (use caution)

## 🎯 Use Cases

### Business Intelligence
- Track brand awareness
- Monitor competitor trends
- Identify market opportunities
- Measure campaign impact

### Content Strategy
- Find trending topics
- Optimize SEO keywords
- Plan content calendar
- Identify audience interests

### Market Research
- Analyze consumer behavior
- Track industry trends
- Geographic market analysis
- Seasonal pattern detection

### Academic Research
- Study public interest
- Analyze social phenomena
- Track event impact
- Historical trend analysis

## 🔧 Customization

### Changing Theme

Edit `.streamlit/config.toml`:

```toml
[theme]
primaryColor = "#FF4B4B"  # Your color
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
```

### Adding New Features

The app is modular and easy to extend:

1. **Add New Visualizations**
   - Create function in app.py
   - Add to appropriate tab
   - Use matplotlib or plotly

2. **Add New Metrics**
   - Extend `calculate_statistics()` function
   - Display in Statistics tab
   - Add to export summary

3. **Add New Data Sources**
   - Integrate other APIs
   - Combine with Google Trends
   - Create comparison views

## 📊 Example Analyses

### Technology Trends
```
Keywords: Python, JavaScript, Java, C++, Go
Timeframe: Last 5 Years
Region: Worldwide
```
**Insights:** Track programming language popularity over time

### Brand Comparison
```
Keywords: iPhone, Samsung Galaxy, Google Pixel
Timeframe: Last Year
Region: United States
```
**Insights:** Compare smartphone brand interest

### Seasonal Patterns
```
Keywords: Christmas Shopping
Timeframe: Last 5 Years
Region: Worldwide
```
**Insights:** Identify yearly seasonal spikes

### Event Impact
```
Keywords: Olympics
Timeframe: Since 2004
Region: Worldwide
```
**Insights:** See impact of major events

## 🐛 Troubleshooting

### App Won't Start

**Error:** `ModuleNotFoundError`
```bash
pip install -r requirements.txt
```

**Error:** `Port already in use`
```bash
streamlit run app.py --server.port 8502
```

### No Data Returned

**Possible Causes:**
- Rate limit reached (wait 1-2 minutes)
- Invalid keyword
- No data for timeframe/region combination
- Internet connection issue

**Solutions:**
- Try popular keywords
- Change timeframe
- Use worldwide region
- Check internet connection

### Slow Performance

**Solutions:**
- Clear cache: Click "Clear cache" in menu
- Reduce number of keywords
- Use shorter timeframe
- Close other browser tabs

### Visualization Issues

**Solutions:**
- Refresh the page
- Clear browser cache
- Try different browser
- Check matplotlib installation

## 🚀 Deployment

### Deploy to Streamlit Cloud

1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect repository
4. Deploy!

### Deploy to Heroku

1. Create `Procfile`:
   ```
   web: streamlit run app.py --server.port $PORT
   ```

2. Deploy:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

### Deploy to AWS/GCP

Use Docker container:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

## 📚 Resources

### Documentation
- [Streamlit Docs](https://docs.streamlit.io)
- [Google Trends API](https://pypi.org/project/pytrends/)
- [Matplotlib Gallery](https://matplotlib.org/stable/gallery/)

### Tutorials
- [Streamlit Tutorial](https://docs.streamlit.io/library/get-started)
- [Data Visualization Best Practices](https://www.storytellingwithdata.com/)

### Community
- [Streamlit Forum](https://discuss.streamlit.io/)
- [GitHub Issues](https://github.com/streamlit/streamlit/issues)

## 🎓 Learning Path

### Beginner
1. Run the app with default settings
2. Try different keywords
3. Explore all tabs
4. Download data

### Intermediate
1. Compare multiple keywords
2. Analyze regional differences
3. Interpret statistics
4. Use forecasting

### Advanced
1. Customize visualizations
2. Add new features
3. Integrate other data sources
4. Deploy to cloud

## 🔐 Privacy & Security

- No data is stored permanently
- Session data cleared on browser close
- No user tracking
- All data from Google Trends public API
- HTTPS recommended for deployment

## 📝 License

This project is open-source and available for educational purposes.

## 🤝 Contributing

Contributions welcome! Areas for improvement:

- Additional visualizations
- More statistical tests
- Advanced forecasting models
- Export to PDF/PowerPoint
- Real-time monitoring
- Email alerts
- Database integration

## 📞 Support

For issues or questions:

1. Check this README
2. Review TROUBLESHOOTING.md
3. Check Streamlit documentation
4. Open GitHub issue

## 🎉 Acknowledgments

- Google Trends for data API
- Streamlit for amazing framework
- Python data science community

---

**Ready to analyze trends? Run `streamlit run app.py` and start exploring! 🚀📊**

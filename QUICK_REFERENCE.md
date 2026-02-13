# 🚀 Quick Reference Card

## ⚡ Installation (One Command)
```bash
pip install -r requirements.txt
```

## 🎯 Run Commands

### Interactive Mode
```bash
python main.py
```

### Web Dashboard
```bash
streamlit run streamlit_app.py
```

### Examples
```bash
python example_usage.py
```

## 📝 Common Keywords to Try

| Category | Keywords |
|----------|----------|
| **Technology** | Python, JavaScript, Artificial Intelligence, Machine Learning, ChatGPT |
| **Business** | Tesla, Apple, Amazon, Google, Microsoft |
| **Sports** | FIFA World Cup, Olympics, IPL, NBA, Cricket |
| **Entertainment** | Netflix, Spotify, YouTube, TikTok, Instagram |
| **Finance** | Bitcoin, Cryptocurrency, Stock Market, NFT, Ethereum |
| **Health** | COVID-19, Vaccine, Mental Health, Fitness, Yoga |
| **Education** | Online Learning, Python Course, Data Science, MBA |

## ⏰ Timeframe Options

| Code | Description |
|------|-------------|
| `today 1-m` | Last month |
| `today 3-m` | Last 3 months |
| `today 12-m` | Last year (default) |
| `today 5-y` | Last 5 years |
| `all` | Since 2004 |

## 🌍 Popular Region Codes

| Code | Country |
|------|---------|
| `` | Worldwide (default) |
| `US` | United States |
| `IN` | India |
| `GB` | United Kingdom |
| `CA` | Canada |
| `AU` | Australia |
| `DE` | Germany |
| `FR` | France |
| `JP` | Japan |
| `BR` | Brazil |

## 📂 Output Files

### Data Files (in `data/`)
- `cleaned_data.csv` - Time series data
- `regional_interest.csv` - Country breakdown

### Visualizations (in `outputs/`)
- `trend_plot.png` - Main trend chart
- `moving_average_plot.png` - MA analysis
- `region_plot_*.png` - Regional charts
- `related_queries_*.png` - Query analysis
- `correlation_heatmap.png` - Multi-keyword
- `forecast_*.png` - Predictions

## 🔧 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| `python not found` | Use `python3` or add Python to PATH |
| `pip not found` | Run `python -m pip install ...` |
| `No data available` | Try different keyword/timeframe |
| `Rate limit error` | Wait 1-2 minutes, try again |
| `Import error` | Run `pip install -r requirements.txt` |

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| `README.md` | Complete documentation |
| `QUICKSTART.md` | 5-minute getting started |
| `TUTORIAL.md` | Code explanation |
| `INSTALLATION.md` | Setup instructions |
| `PROJECT_SUMMARY.md` | Project overview |
| `QUICK_REFERENCE.md` | This file |

## 💡 Pro Tips

1. **Multiple Keywords**: Separate with commas: `Python, Java, JavaScript`
2. **Specific Dates**: Use format: `2023-01-01 2024-12-31`
3. **Save Time**: Use Streamlit dashboard for quick exploration
4. **Automation**: Import `GoogleTrendsAnalyzer` class in your scripts
5. **Rate Limits**: Wait 1-2 minutes between API calls

## 🎨 Customization Quick Edits

### Change Figure Size
```python
# In main.py, line ~15
plt.rcParams['figure.figsize'] = (16, 8)  # Width, Height
```

### Change Color Scheme
```python
# In main.py, line ~14
sns.set_style("darkgrid")  # white, dark, whitegrid, darkgrid
```

### Change DPI (Resolution)
```python
# In create_visualizations(), change:
plt.savefig('file.png', dpi=300)  # Higher = better quality
```

## 📊 Example Analysis Flow

```
1. Run: python main.py
2. Enter: Artificial Intelligence
3. Timeframe: today 12-m (press Enter)
4. Region: (press Enter for worldwide)
5. Wait for data fetching...
6. Review statistics in console
7. Forecast: yes
8. Days: 30
9. Check outputs/ folder for charts
10. Check data/ folder for CSV files
```

## 🚀 Next Steps

1. ✅ Install dependencies
2. ✅ Run first analysis
3. ✅ Explore outputs
4. ✅ Try different keywords
5. ✅ Read TUTORIAL.md
6. ✅ Customize code
7. ✅ Build your own features

## 📞 Need Help?

1. Check error message
2. Read INSTALLATION.md
3. Review TUTORIAL.md
4. Search error on Google
5. Check package documentation

---

**Keep this card handy for quick reference! 📌**

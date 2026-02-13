# 🚀 Quick Start Guide

Get up and running with Google Trends Analyzer in 5 minutes!

## ⚡ Installation (2 minutes)

### Step 1: Install Python
Make sure you have Python 3.8+ installed:
```bash
python --version
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

That's it! You're ready to go.

## 🎯 Your First Analysis (3 minutes)

### Option 1: Interactive Mode (Recommended for Beginners)

Run the main script:
```bash
python main.py
```

Follow the prompts:
1. Enter keyword: `Artificial Intelligence`
2. Timeframe: Press Enter (uses default: last 12 months)
3. Region: Press Enter (uses worldwide)
4. Forecast: Type `yes` and press Enter

### Option 2: Streamlit Dashboard (Interactive Web Interface)

Launch the dashboard:
```bash
streamlit run streamlit_app.py
```

Your browser will open automatically. Then:
1. Enter keyword in the sidebar
2. Click "Fetch Data"
3. Explore the tabs!

## 📊 What You'll Get

After running, check these folders:
- `data/` - CSV files with your data
- `outputs/` - Beautiful PNG visualizations

## 💡 Try These Examples

### Example 1: Compare Tech Giants
```
Keywords: Apple, Google, Microsoft
Timeframe: today 5-y
Region: (leave empty)
```

### Example 2: Regional Analysis
```
Keywords: Football
Timeframe: today 12-m
Region: GB
```

### Example 3: Trending Topic
```
Keywords: Climate Change
Timeframe: today 12-m
Region: (leave empty)
```

## 🎓 Next Steps

1. Read the full [README.md](README.md) for detailed documentation
2. Check [example_usage.py](example_usage.py) for programmatic usage
3. Customize visualizations in `main.py`
4. Share your insights!

## ❓ Common Questions

**Q: How often can I fetch data?**
A: Google Trends has rate limits. Wait 1-2 minutes between requests.

**Q: Why is my keyword showing no data?**
A: Try a different timeframe or region. Some combinations have limited data.

**Q: Can I analyze multiple keywords?**
A: Yes! Separate them with commas: `Python, Java, JavaScript`

**Q: How accurate is the forecast?**
A: It's a simple linear regression for demonstration. For production, use advanced models.

## 🆘 Need Help?

- Check the [README.md](README.md) for detailed documentation
- Review error messages carefully
- Ensure all dependencies are installed
- Try a different keyword or timeframe

## 🎉 You're All Set!

Start exploring search trends and discovering insights. Happy analyzing! 📊

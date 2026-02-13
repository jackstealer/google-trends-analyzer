# 📊 Google Trends Analyzer Pro

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Streamlit](https://img.shields.io/badge/streamlit-1.28.0-red)
![Status](https://img.shields.io/badge/status-active-success)

**Professional search trend analysis with comprehensive EDA and visualizations**

[Features](#features) • [Demo](#demo) • [Installation](#installation) • [Usage](#usage) • [Documentation](#documentation)

</div>

---

## 🌟 Features

### 📈 Dual Interface
- **CLI Application** - Fast, scriptable command-line interface
- **Web Dashboard** - Beautiful Streamlit-powered web application

### 🎯 Core Capabilities
- ✅ Real-time Google Trends data fetching
- ✅ Multi-keyword comparison (up to 5)
- ✅ Comprehensive statistical analysis
- ✅ Professional visualizations
- ✅ Geographic distribution analysis
- ✅ Related queries discovery
- ✅ Trend forecasting with ML
- ✅ Data export (CSV, PNG)

### 🎨 Professional UI
- Modern gradient design
- Responsive layout
- Interactive charts
- Real-time updates
- Mobile-friendly

## 📸 Screenshots

### Web Dashboard
![Dashboard](https://via.placeholder.com/800x400?text=Dashboard+Screenshot)

### CLI Interface
![CLI](https://via.placeholder.com/800x400?text=CLI+Screenshot)

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Internet connection

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/google-trends-analyzer.git
cd google-trends-analyzer

# Install dependencies
pip install -r requirements.txt
```

### Run Web Dashboard

```bash
streamlit run app.py
```

Opens at `http://localhost:8501`

### Run CLI Application

```bash
python main.py
```

## 📖 Usage

### Web Dashboard

1. Enter keywords in sidebar
2. Select timeframe and region
3. Click "Analyze"
4. Explore results in tabs
5. Download data

### CLI Application

```python
from main import GoogleTrendsAnalyzer

analyzer = GoogleTrendsAnalyzer()
analyzer.fetch_data(['Python'], 'today 12-m', '')
analyzer.clean_data()
analyzer.perform_eda()
analyzer.create_visualizations()
```

## 📊 Example Analyses

### Technology Trends
```
Keywords: Python, JavaScript, Java
Timeframe: Last 5 Years
Region: Worldwide
```

### Brand Comparison
```
Keywords: iPhone, Samsung, Google Pixel
Timeframe: Last Year
Region: United States
```

### Event Impact
```
Keywords: Olympics
Timeframe: Since 2004
Region: Worldwide
```

## 🛠️ Tech Stack

- **Backend**: Python 3.8+
- **API**: pytrends (Google Trends)
- **Data**: pandas, numpy
- **Visualization**: matplotlib, seaborn
- **ML**: scikit-learn
- **Web**: Streamlit
- **UI**: Custom CSS

## 📁 Project Structure

```
google-trends-analyzer/
├── app.py                  # Streamlit web application
├── main.py                 # CLI application
├── requirements.txt        # Python dependencies
├── .streamlit/
│   └── config.toml        # Streamlit configuration
├── data/                   # Data exports
├── outputs/                # Visualization exports
├── .github/
│   └── workflows/         # CI/CD pipelines
└── docs/                   # Documentation
```

## 🎓 Documentation

- [Quick Start Guide](QUICKSTART.md)
- [Complete Tutorial](TUTORIAL.md)
- [Installation Guide](INSTALLATION.md)
- [Troubleshooting](TROUBLESHOOTING.md)
- [CLI vs Streamlit](CLI_VS_STREAMLIT.md)
- [API Reference](README.md)

## 🤝 Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Ways to Contribute
- 🐛 Report bugs
- 💡 Suggest features
- 📝 Improve documentation
- 🔧 Submit pull requests

## 📝 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file.

## ⚠️ Rate Limits

Google Trends has rate limits:
- Wait 5 minutes between requests
- Use popular keywords
- Avoid rapid consecutive requests
- Consider using VPN if blocked

## 🔮 Roadmap

- [ ] Advanced forecasting (ARIMA, Prophet)
- [ ] PDF report generation
- [ ] Email notifications
- [ ] Database integration
- [ ] Real-time monitoring
- [ ] Social media integration
- [ ] Multi-language support
- [ ] Docker deployment

## 🙏 Acknowledgments

- Google Trends for data API
- pytrends library maintainers
- Streamlit team
- Python data science community

## 📞 Support

- 📧 Email: support@example.com
- 💬 Issues: [GitHub Issues](https://github.com/yourusername/google-trends-analyzer/issues)
- 📖 Docs: [Documentation](README.md)

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/google-trends-analyzer&type=Date)](https://star-history.com/#yourusername/google-trends-analyzer&Date)

---

<div align="center">

**Made with ❤️ by [Your Name]**

[⬆ Back to Top](#-google-trends-analyzer-pro)

</div>

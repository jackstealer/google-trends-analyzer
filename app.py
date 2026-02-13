"""
Google Trends Analyzer - Professional Dashboard
Ultra-polished, production-ready web application
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pytrends.request import TrendReq
from datetime import datetime, timedelta
from sklearn.linear_model import LinearRegression
import time
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Google Trends Analyzer Pro",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional CSS styling
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main container */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e3c72 0%, #2a5298 100%);
    }
    
    [data-testid="stSidebar"] .stMarkdown,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: white !important;
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    
    .main-header h1 {
        color: white;
        font-size: 3rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .main-header p {
        color: rgba(255,255,255,0.9);
        font-size: 1.2rem;
        margin-top: 0.5rem;
    }
    
    /* Card styling */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
        transition: transform 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
    }
    
    /* Button styling */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
        font-weight: 600;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 1.5rem;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Sidebar button text visibility */
    [data-testid="stSidebar"] .stButton>button {
        color: white !important;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: white;
        border-radius: 10px;
        padding: 0.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        background-color: #f0f2f6;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    /* Info boxes */
    .info-banner {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    /* Metric styling */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        color: #667eea;
    }
    
    /* Success/Error boxes */
    .stSuccess, .stError, .stWarning, .stInfo {
        border-radius: 10px;
        padding: 1rem;
        font-weight: 500;
    }
    
    /* Sidebar info box */
    [data-testid="stSidebar"] .stAlert {
        background-color: rgba(255,255,255,0.15) !important;
        border: 1px solid rgba(255,255,255,0.3);
        color: white !important;
    }
    
    [data-testid="stSidebar"] .stAlert * {
        color: white !important;
    }
    
    [data-testid="stSidebar"] .stCaption {
        color: rgba(255,255,255,0.9) !important;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background-color: white;
        border-radius: 10px;
        font-weight: 600;
    }
    
    /* DataFrame styling */
    .dataframe {
        border-radius: 10px;
        overflow: hidden;
    }
    
    /* Loading animation */
    .stSpinner > div {
        border-top-color: #667eea !important;
    }
    
    /* Sidebar input styling */
    [data-testid="stSidebar"] .stTextInput>div>div>input {
        background-color: rgba(255,255,255,0.95) !important;
        color: #2c3e50 !important;
        border: 2px solid rgba(255,255,255,0.3);
        border-radius: 8px;
        font-weight: 500;
    }
    
    [data-testid="stSidebar"] .stSelectbox>div>div>div {
        background-color: rgba(255,255,255,0.95) !important;
        color: #2c3e50 !important;
        border: 2px solid rgba(255,255,255,0.3);
        border-radius: 8px;
    }
    
    [data-testid="stSidebar"] .stSelectbox label {
        color: white !important;
        font-weight: 600;
    }
    
    /* Dropdown menu options */
    [data-testid="stSidebar"] [role="listbox"] {
        background-color: white !important;
    }
    
    [data-testid="stSidebar"] [role="option"] {
        color: #2c3e50 !important;
        background-color: white !important;
    }
    
    [data-testid="stSidebar"] [role="option"]:hover {
        background-color: #f0f2f6 !important;
    }
    
    [data-testid="stSidebar"] .stTextInput label {
        color: white !important;
        font-weight: 600;
    }
    
    [data-testid="stSidebar"] input::placeholder {
        color: #95a5a6 !important;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #764ba2;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'data_fetched' not in st.session_state:
    st.session_state.data_fetched = False
if 'interest_df' not in st.session_state:
    st.session_state.interest_df = None
if 'analysis_history' not in st.session_state:
    st.session_state.analysis_history = []
if 'last_fetch_time' not in st.session_state:
    st.session_state.last_fetch_time = None

# Helper Functions
@st.cache_data(ttl=7200, show_spinner=False)
def fetch_google_trends_data(keywords, timeframe, region):
    """Fetch data from Google Trends API with comprehensive error handling"""
    
    # Add significant delay before any request
    time.sleep(5)
    
    try:
        # Initialize with minimal parameters
        pytrends = TrendReq(hl='en-US', tz=360)
        
        # Build payload with delay
        time.sleep(3)
        pytrends.build_payload(keywords, cat=0, timeframe=timeframe, geo=region, gprop='')
        
        # Fetch interest over time with delay
        time.sleep(3)
        interest_df = pytrends.interest_over_time()
        
        if interest_df is None or interest_df.empty:
            return None, None, None, "NO_DATA"
        
        if 'isPartial' in interest_df.columns:
            interest_df = interest_df.drop('isPartial', axis=1)
        
        # Try to fetch additional data with longer delays
        related_queries = None
        regional_interest = None
        
        try:
            time.sleep(5)
            related_queries = pytrends.related_queries()
        except Exception as e:
            if "429" in str(e):
                # If we get 429 on related queries, still return main data
                pass
            else:
                pass
        
        try:
            time.sleep(5)
            regional_interest = pytrends.interest_by_region(
                resolution='COUNTRY', inc_low_vol=True, inc_geo_code=False
            )
        except Exception as e:
            if "429" in str(e):
                # If we get 429 on regional, still return main data
                pass
            else:
                pass
        
        return interest_df, related_queries, None, regional_interest
    
    except Exception as e:
        error_msg = str(e)
        
        # Check for rate limit
        if "429" in error_msg or "Too Many Requests" in error_msg or "Response 429" in error_msg:
            return None, None, None, "RATE_LIMIT_429"
        
        # Check for other common errors
        if "400" in error_msg:
            return None, None, None, "INVALID_REQUEST"
        
        if "timeout" in error_msg.lower():
            return None, None, None, "TIMEOUT"
        
        return None, None, None, f"ERROR: {error_msg[:100]}"

def calculate_statistics(df, keyword):
    """Calculate comprehensive statistics"""
    stats = {
        'mean': df[keyword].mean(),
        'median': df[keyword].median(),
        'std': df[keyword].std(),
        'min': df[keyword].min(),
        'max': df[keyword].max(),
        'peak_date': df[keyword].idxmax(),
        'peak_value': df[keyword].max(),
    }
    
    if len(df) > 1:
        first_value = df[keyword].iloc[0]
        last_value = df[keyword].iloc[-1]
        stats['growth_rate'] = ((last_value - first_value) / first_value) * 100 if first_value != 0 else 0
    else:
        stats['growth_rate'] = 0
    
    return stats

def create_professional_plot(df, keywords, plot_type='line'):
    """Create professional-looking plots"""
    plt.style.use('seaborn-v0_8-darkgrid')
    colors = ['#667eea', '#764ba2', '#f093fb', '#4facfe', '#43e97b']
    
    fig, ax = plt.subplots(figsize=(14, 7))
    fig.patch.set_facecolor('white')
    ax.set_facecolor('#f8f9fa')
    
    if plot_type == 'line':
        for i, keyword in enumerate(keywords):
            if keyword in df.columns:
                ax.plot(df.index, df[keyword], 
                       color=colors[i % len(colors)],
                       linewidth=3, 
                       label=keyword,
                       marker='o',
                       markersize=4,
                       alpha=0.8)
        
        ax.set_xlabel('Date', fontsize=14, fontweight='bold', color='#2c3e50')
        ax.set_ylabel('Search Interest', fontsize=14, fontweight='bold', color='#2c3e50')
        ax.set_title('Search Interest Over Time', fontsize=18, fontweight='bold', 
                    color='#2c3e50', pad=20)
        ax.legend(fontsize=12, frameon=True, shadow=True, fancybox=True)
        ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
        
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    return fig

def create_regional_plot(regional_df, keyword, top_n=15):
    """Create professional regional plot"""
    if keyword not in regional_df.columns:
        return None
    
    top_regions = regional_df[keyword].sort_values(ascending=False).head(top_n)
    
    fig, ax = plt.subplots(figsize=(12, 8))
    fig.patch.set_facecolor('white')
    
    colors = plt.cm.viridis(np.linspace(0.3, 0.9, len(top_regions)))
    bars = ax.barh(range(len(top_regions)), top_regions.values, 
                   color=colors, edgecolor='white', linewidth=2)
    
    ax.set_yticks(range(len(top_regions)))
    ax.set_yticklabels(top_regions.index, fontsize=11, fontweight='500')
    ax.set_xlabel('Search Interest', fontsize=13, fontweight='bold', color='#2c3e50')
    ax.set_title(f'Top {top_n} Countries: {keyword}', 
                fontsize=16, fontweight='bold', color='#2c3e50', pad=20)
    ax.invert_yaxis()
    ax.set_facecolor('#f8f9fa')
    ax.grid(True, alpha=0.3, axis='x', linestyle='--')
    
    for i, (bar, value) in enumerate(zip(bars, top_regions.values)):
        ax.text(value + 1, i, f'{value:.0f}', 
               va='center', fontsize=10, fontweight='600', color='#2c3e50')
    
    plt.tight_layout()
    return fig

def create_forecast_plot(df, keyword, days=30):
    """Create professional forecast plot"""
    df_copy = df.copy()
    df_copy['days'] = (df_copy.index - df_copy.index.min()).days
    
    X = df_copy[['days']].values
    y = df_copy[keyword].values
    
    model = LinearRegression()
    model.fit(X, y)
    
    last_day = df_copy['days'].max()
    future_days = np.array([[last_day + i] for i in range(1, days + 1)])
    predictions = model.predict(future_days)
    
    last_date = df_copy.index.max()
    future_dates = pd.date_range(start=last_date + timedelta(days=1), periods=days)
    
    fig, ax = plt.subplots(figsize=(14, 7))
    fig.patch.set_facecolor('white')
    ax.set_facecolor('#f8f9fa')
    
    ax.plot(df_copy.index, df_copy[keyword], 
           color='#667eea', linewidth=3, label='Historical', 
           marker='o', markersize=4, alpha=0.8)
    ax.plot(future_dates, predictions, 
           color='#f093fb', linewidth=3, linestyle='--', 
           label=f'{days}-Day Forecast', marker='s', markersize=5)
    ax.axvline(x=last_date, color='#e74c3c', linestyle=':', 
              linewidth=2, label='Forecast Start', alpha=0.7)
    
    ax.set_xlabel('Date', fontsize=14, fontweight='bold', color='#2c3e50')
    ax.set_ylabel('Search Interest', fontsize=14, fontweight='bold', color='#2c3e50')
    ax.set_title(f'Trend Forecast: {keyword}', fontsize=18, fontweight='bold', 
                color='#2c3e50', pad=20)
    ax.legend(fontsize=12, frameon=True, shadow=True, fancybox=True)
    ax.grid(True, alpha=0.3, linestyle='--')
    
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    r2_score = model.score(X, y)
    return fig, r2_score

# Main App
def main():
    # Professional Header
    st.markdown("""
    <div class="main-header">
        <h1>📊 Google Trends Analyzer Pro</h1>
        <p>Professional Search Trend Analysis & Insights Platform</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### 🔍 Search Configuration")
        st.markdown("---")
        
        keywords_input = st.text_input(
            "Keywords",
            value="Artificial Intelligence",
            help="Enter keywords separated by commas (max 5)",
            placeholder="e.g., Python, JavaScript"
        )
        keywords = [k.strip() for k in keywords_input.split(',') if k.strip()][:5]
        
        if len(keywords) > 5:
            st.warning("⚠️ Maximum 5 keywords allowed")
        
        timeframe_options = {
            "Last Hour": "now 1-H",
            "Last 4 Hours": "now 4-H",
            "Last Day": "now 1-d",
            "Last 7 Days": "now 7-d",
            "Last Month": "today 1-m",
            "Last 3 Months": "today 3-m",
            "Last Year": "today 12-m",
            "Last 5 Years": "today 5-y",
            "Since 2004": "all"
        }
        
        timeframe_label = st.selectbox(
            "Timeframe",
            options=list(timeframe_options.keys()),
            index=6
        )
        timeframe = timeframe_options[timeframe_label]
        
        region_options = {
            "🌍 Worldwide": "",
            "🇺🇸 United States": "US",
            "🇮🇳 India": "IN",
            "🇬🇧 United Kingdom": "GB",
            "🇨🇦 Canada": "CA",
            "🇦🇺 Australia": "AU",
            "🇩🇪 Germany": "DE",
            "🇫🇷 France": "FR",
            "🇯🇵 Japan": "JP",
            "🇧🇷 Brazil": "BR"
        }
        
        region_label = st.selectbox(
            "Region",
            options=list(region_options.keys()),
            index=0
        )
        region = region_options[region_label]
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            fetch_button = st.button("🚀 Analyze", type="primary", use_container_width=True)
        
        with col2:
            if st.button("🔄 Reset", use_container_width=True):
                fetch_google_trends_data.clear()
                st.session_state.data_fetched = False
                st.session_state.interest_df = None
                st.success("✅ Reset complete!")
                st.rerun()
        
        if fetch_button:
            if not keywords:
                st.error("❌ Please enter at least one keyword")
            else:
                # Strict rate limit check - 5 minutes
                if st.session_state.last_fetch_time:
                    time_since_last = (datetime.now() - st.session_state.last_fetch_time).seconds
                    if time_since_last < 300:  # 5 minutes
                        wait_time = 300 - time_since_last
                        minutes = wait_time // 60
                        seconds = wait_time % 60
                        st.error(f"⏳ Please wait {minutes}m {seconds}s before next request")
                        st.warning("""
                        **Rate Limit Protection Active**
                        
                        To prevent Google from blocking your IP, you must wait 5 minutes between requests.
                        
                        **Alternative:** Use the CLI version (`python main.py`) which may have different rate limits.
                        """)
                        st.stop()
                
                # Clear all caches
                st.cache_data.clear()
                
                with st.spinner("🔄 Fetching data... This will take 30-60 seconds due to rate limit protection..."):
                    result = fetch_google_trends_data(keywords, timeframe, region)
                    
                    if result and len(result) == 4:
                        interest_df, related_queries, _, regional_interest = result
                        
                        # Handle different error types
                        if regional_interest == "RATE_LIMIT_429":
                            st.error("🚫 RATE LIMIT ERROR (429)")
                            st.warning("""
                            **Your IP has been temporarily blocked by Google Trends.**
                            
                            **SOLUTION:**
                            1. ⏰ **Wait 10-15 minutes** (not 2-3 minutes)
                            2. 🔄 **Close and reopen your browser**
                            3. 🌐 **Try using a VPN** if available
                            4. 💻 **Use the CLI version instead:** `python main.py`
                            5. 📱 **Try from a different network** (mobile hotspot)
                            
                            **Why this happens:**
                            Google Trends has strict rate limits. Multiple requests in a short time trigger a temporary IP ban.
                            
                            **The ban usually lifts after 10-15 minutes of no activity.**
                            """)
                            st.session_state.last_fetch_time = datetime.now()
                            st.stop()
                        
                        elif regional_interest == "NO_DATA":
                            st.error("❌ No data available for these parameters")
                            st.info("""
                            **Try these working examples:**
                            - Keyword: **Python** | Timeframe: **Last Year** | Region: **Worldwide**
                            - Keyword: **iPhone** | Timeframe: **Last Year** | Region: **United States**
                            - Keyword: **COVID** | Timeframe: **Last 5 Years** | Region: **Worldwide**
                            """)
                        
                        elif regional_interest == "INVALID_REQUEST":
                            st.error("❌ Invalid request parameters")
                            st.info("Check your keyword spelling and try simpler terms")
                        
                        elif regional_interest == "TIMEOUT":
                            st.error("❌ Request timeout")
                            st.info("Try again with a shorter timeframe or different keyword")
                        
                        elif isinstance(regional_interest, str) and regional_interest.startswith("ERROR"):
                            st.error(f"❌ {regional_interest}")
                            st.info("Try different parameters or wait a moment")
                        
                        elif interest_df is not None and not interest_df.empty:
                            st.session_state.interest_df = interest_df
                            st.session_state.related_queries = related_queries
                            st.session_state.regional_interest = regional_interest
                            st.session_state.keywords = keywords
                            st.session_state.data_fetched = True
                            st.session_state.timeframe_label = timeframe_label
                            st.session_state.region_label = region_label
                            st.session_state.last_fetch_time = datetime.now()
                            
                            st.session_state.analysis_history.append({
                                'timestamp': datetime.now(),
                                'keywords': ', '.join(keywords),
                                'timeframe': timeframe_label,
                                'region': region_label
                            })
                            
                            st.success("✅ Analysis complete!")
                            st.rerun()
                        else:
                            st.error("❌ Unexpected error occurred")
                            st.info("Please try again with different parameters")
        
        st.markdown("---")
        st.markdown("### 💡 Important")
        st.error("""
        **⚠️ RATE LIMIT ACTIVE**
        
        Google Trends is currently blocking rapid requests. 
        
        **You MUST wait 5 minutes between requests.**
        """)
        
        st.info("""
        **Working Keywords:**
        • Python
        • iPhone  
        • COVID
        • Netflix
        
        **Best Settings:**
        • Timeframe: Last Year
        • Region: Worldwide
        """)
        
        # Show cooldown timer
        if st.session_state.last_fetch_time:
            time_since_last = (datetime.now() - st.session_state.last_fetch_time).seconds
            if time_since_last < 300:  # 5 minutes
                remaining = 300 - time_since_last
                minutes = remaining // 60
                seconds = remaining % 60
                st.warning(f"⏳ **Cooldown: {minutes}m {seconds}s**")
                st.caption("Analyze button will be blocked until cooldown ends")
            else:
                st.success("✅ Ready to fetch data!")
        
        if st.session_state.analysis_history:
            st.markdown("---")
            st.markdown("### 📜 History")
            for item in st.session_state.analysis_history[-3:]:
                st.caption(f"🔹 {item['keywords']}")
    
    # Main Content
    if st.session_state.data_fetched and st.session_state.interest_df is not None:
        df = st.session_state.interest_df
        keywords = st.session_state.keywords
        
        # Info Banner
        st.markdown(f"""
        <div class="info-banner">
            <strong>📊 Analysis:</strong> {', '.join(keywords)} | 
            <strong>⏰ Period:</strong> {st.session_state.timeframe_label} | 
            <strong>🌍 Region:</strong> {st.session_state.region_label} | 
            <strong>📈 Data Points:</strong> {len(df)}
        </div>
        """, unsafe_allow_html=True)
        
        # Tabs
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📈 Overview", "📊 Analytics", "🌍 Geographic", "🔗 Related", "🔮 Forecast"
        ])
        
        with tab1:
            st.markdown("### 📈 Trend Analysis")
            fig = create_professional_plot(df, keywords)
            st.pyplot(fig)
            plt.close()
            
            if len(keywords) == 1:
                keyword = keywords[0]
                stats = calculate_statistics(df, keyword)
                
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Average Interest", f"{stats['mean']:.1f}", 
                             delta=f"{stats['growth_rate']:.1f}%")
                with col2:
                    st.metric("Peak Interest", f"{stats['peak_value']:.0f}")
                with col3:
                    st.metric("Volatility", f"{stats['std']:.1f}")
                with col4:
                    st.metric("Data Points", len(df))
            
            with st.expander("📋 View Raw Data"):
                st.dataframe(df, use_container_width=True, height=400)
        
        with tab2:
            st.markdown("### 📊 Statistical Analysis")
            
            for keyword in keywords:
                st.markdown(f"#### 🔹 {keyword}")
                stats = calculate_statistics(df, keyword)
                
                col1, col2, col3, col4, col5 = st.columns(5)
                
                metrics = [
                    ("Mean", f"{stats['mean']:.2f}"),
                    ("Median", f"{stats['median']:.2f}"),
                    ("Max", f"{stats['max']:.0f}"),
                    ("Min", f"{stats['min']:.0f}"),
                    ("Growth", f"{stats['growth_rate']:.1f}%")
                ]
                
                for col, (label, value) in zip([col1, col2, col3, col4, col5], metrics):
                    with col:
                        st.metric(label, value)
                
                st.info(f"🏆 Peak: {stats['peak_value']:.0f} on {stats['peak_date'].strftime('%Y-%m-%d')}")
                st.markdown("---")
        
        with tab3:
            st.markdown("### 🌍 Geographic Distribution")
            
            if st.session_state.regional_interest is not None and not st.session_state.regional_interest.empty:
                regional_df = st.session_state.regional_interest
                
                top_n = st.slider("Number of countries", 5, 30, 15, key="regional_slider")
                
                for keyword in keywords:
                    if keyword in regional_df.columns:
                        st.markdown(f"#### 🔹 {keyword}")
                        fig = create_regional_plot(regional_df, keyword, top_n)
                        if fig:
                            st.pyplot(fig)
                            plt.close()
                        st.markdown("---")
            else:
                st.info("📍 No regional data available for this query")
        
        with tab4:
            st.markdown("### 🔗 Related Queries")
            
            if st.session_state.related_queries:
                for keyword in keywords:
                    if keyword in st.session_state.related_queries:
                        st.markdown(f"#### 🔹 {keyword}")
                        
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.markdown("**🔥 Top Queries**")
                            top_queries = st.session_state.related_queries[keyword]['top']
                            if top_queries is not None and not top_queries.empty:
                                st.dataframe(top_queries.head(10), use_container_width=True, height=350)
                            else:
                                st.info("No data available")
                        
                        with col2:
                            st.markdown("**📈 Rising Queries**")
                            rising_queries = st.session_state.related_queries[keyword]['rising']
                            if rising_queries is not None and not rising_queries.empty:
                                st.dataframe(rising_queries.head(10), use_container_width=True, height=350)
                            else:
                                st.info("No data available")
                        
                        st.markdown("---")
            else:
                st.info("🔗 No related queries data available")
        
        with tab5:
            st.markdown("### 🔮 Trend Forecasting")
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                forecast_keyword = st.selectbox("Select keyword", keywords, key="forecast_keyword")
            
            with col2:
                forecast_days = st.slider("Forecast days", 7, 90, 30, key="forecast_days")
            
            if st.button("🎯 Generate Forecast", type="primary", use_container_width=True):
                with st.spinner("Creating forecast..."):
                    fig, r2_score = create_forecast_plot(df, forecast_keyword, forecast_days)
                    st.pyplot(fig)
                    plt.close()
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("R² Score", f"{r2_score:.4f}")
                    with col2:
                        st.metric("Forecast Period", f"{forecast_days} days")
                    with col3:
                        accuracy = "Excellent" if r2_score > 0.8 else "Good" if r2_score > 0.6 else "Moderate"
                        st.metric("Model Quality", accuracy)
                    
                    st.warning("⚠️ Simple linear model for demonstration. Use ARIMA/Prophet for production.")
        
        # Download Section
        st.markdown("---")
        st.markdown("### 💾 Export Data")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            csv_data = df.to_csv(index=True).encode('utf-8')
            st.download_button(
                "📥 Download Trend Data",
                csv_data,
                f"trends_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                "text/csv",
                use_container_width=True
            )
        
        with col2:
            if st.session_state.regional_interest is not None:
                csv_regional = st.session_state.regional_interest.to_csv(index=True).encode('utf-8')
                st.download_button(
                    "🌍 Download Regional Data",
                    csv_regional,
                    f"regional_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    "text/csv",
                    use_container_width=True
                )
        
        with col3:
            st.button("📊 Generate Report", use_container_width=True, disabled=True, 
                     help="Coming soon!")
    
    else:
        # Welcome Screen
        st.markdown("""
        <div style='text-align: center; padding: 3rem;'>
            <h2 style='color: #667eea;'>👋 Welcome to Google Trends Analyzer Pro</h2>
            <p style='font-size: 1.2rem; color: #666; margin-top: 1rem;'>
                Professional-grade search trend analysis platform
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class='metric-card'>
                <h3 style='color: #667eea;'>📈 Trend Analysis</h3>
                <p>Visualize search interest over time with professional charts</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class='metric-card'>
                <h3 style='color: #764ba2;'>🌍 Geographic Insights</h3>
                <p>Discover regional search patterns across countries</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class='metric-card'>
                <h3 style='color: #f093fb;'>🔮 Forecasting</h3>
                <p>Predict future trends with machine learning</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown("### 🚀 Quick Start Guide")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **1. Enter Keywords** 📝
            - Type in the sidebar
            - Separate with commas
            - Max 5 keywords
            
            **2. Select Parameters** ⚙️
            - Choose timeframe
            - Pick region
            - Click Analyze
            """)
        
        with col2:
            st.markdown("""
            **3. Explore Results** 🔍
            - View trend charts
            - Check statistics
            - Analyze regions
            
            **4. Export Data** 💾
            - Download CSV files
            - Generate reports
            - Share insights
            """)
        
        st.markdown("---")
        
        st.markdown("### 💡 Example Keywords")
        
        examples = [
            ("Technology", "Python, JavaScript, Artificial Intelligence"),
            ("Business", "Tesla, Apple, Amazon"),
            ("Entertainment", "Netflix, Spotify, YouTube"),
            ("Health", "COVID, Vaccine, Mental Health")
        ]
        
        cols = st.columns(4)
        for col, (category, keywords) in zip(cols, examples):
            with col:
                st.info(f"**{category}**\n\n{keywords}")

if __name__ == "__main__":
    main()

# Interactive Google Trends Dashboard using Streamlit
# Run with: streamlit run streamlit_app.py

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pytrends.request import TrendReq
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Google Trends Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'data_fetched' not in st.session_state:
    st.session_state.data_fetched = False
if 'interest_df' not in st.session_state:
    st.session_state.interest_df = None

# Title
st.markdown('<h1 class="main-header">📊 Google Trends Analyzer Dashboard</h1>', unsafe_allow_html=True)

# Sidebar
st.sidebar.header("🔍 Search Parameters")

# Input fields
keywords_input = st.sidebar.text_input(
    "Keywords (comma-separated)",
    value="Artificial Intelligence",
    help="Enter one or more keywords separated by commas"
)
keywords = [k.strip() for k in keywords_input.split(',') if k.strip()]

timeframe = st.sidebar.selectbox(
    "Timeframe",
    options=["today 1-m", "today 3-m", "today 12-m", "today 5-y", "all"],
    index=2,
    help="Select the time period for analysis"
)

region = st.sidebar.text_input(
    "Region Code",
    value="",
    help="Leave empty for worldwide, or enter country code (e.g., US, IN, GB)"
)

# Fetch data button
if st.sidebar.button("🚀 Fetch Data", type="primary"):
    with st.spinner("Fetching data from Google Trends..."):
        try:
            # Initialize pytrends
            pytrends = TrendReq(hl='en-US', tz=360)
            
            # Build payload and fetch data
            pytrends.build_payload(keywords, cat=0, timeframe=timeframe, geo=region, gprop='')
            
            # Get interest over time
            interest_df = pytrends.interest_over_time()
            
            if not interest_df.empty:
                # Remove isPartial column
                if 'isPartial' in interest_df.columns:
                    interest_df = interest_df.drop('isPartial', axis=1)
                
                # Store in session state
                st.session_state.interest_df = interest_df
                st.session_state.related_queries = pytrends.related_queries()
                st.session_state.regional_interest = pytrends.interest_by_region(resolution='COUNTRY', inc_low_vol=True, inc_geo_code=False)
                st.session_state.data_fetched = True
                st.session_state.keywords = keywords
                
                st.sidebar.success("✅ Data fetched successfully!")
            else:
                st.sidebar.error("❌ No data available for these parameters.")
                
        except Exception as e:
            st.sidebar.error(f"❌ Error: {str(e)}")

# Main content
if st.session_state.data_fetched and st.session_state.interest_df is not None:
    df = st.session_state.interest_df
    keywords = st.session_state.keywords
    
    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Trends", "📊 Statistics", "🌍 Regional", "🔗 Related Queries"])
    
    # Tab 1: Trends
    with tab1:
        st.header("Search Interest Over Time")
        
        # Line chart
        fig, ax = plt.subplots(figsize=(14, 6))
        for keyword in keywords:
            if keyword in df.columns:
                ax.plot(df.index, df[keyword], marker='o', markersize=3, linewidth=2, label=keyword)
        ax.set_xlabel('Date', fontsize=12)
        ax.set_ylabel('Search Interest (0-100)', fontsize=12)
        ax.set_title('Google Trends: Interest Over Time', fontsize=14, fontweight='bold')
        ax.legend()
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        st.pyplot(fig)
        
        # Moving averages
        if len(keywords) == 1:
            st.subheader("Moving Averages")
            keyword = keywords[0]
            df_ma = df.copy()
            df_ma[f'{keyword}_MA7'] = df_ma[keyword].rolling(window=7, min_periods=1).mean()
            df_ma[f'{keyword}_MA30'] = df_ma[keyword].rolling(window=30, min_periods=1).mean()
            
            fig, ax = plt.subplots(figsize=(14, 6))
            ax.plot(df_ma.index, df_ma[keyword], label='Actual', linewidth=2, alpha=0.7)
            ax.plot(df_ma.index, df_ma[f'{keyword}_MA7'], label='7-Day MA', linewidth=2, linestyle='--')
            ax.plot(df_ma.index, df_ma[f'{keyword}_MA30'], label='30-Day MA', linewidth=2, linestyle='--')
            ax.set_xlabel('Date', fontsize=12)
            ax.set_ylabel('Search Interest (0-100)', fontsize=12)
            ax.set_title(f'Search Trend with Moving Averages: {keyword}', fontsize=14, fontweight='bold')
            ax.legend()
            ax.grid(True, alpha=0.3)
            plt.tight_layout()
            st.pyplot(fig)
        
        # Download data
        st.download_button(
            label="📥 Download Data as CSV",
            data=df.to_csv().encode('utf-8'),
            file_name=f"google_trends_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
    
    # Tab 2: Statistics
    with tab2:
        st.header("Statistical Analysis")
        
        for keyword in keywords:
            if keyword in df.columns:
                st.subheader(f"📊 {keyword}")
                
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("Mean Interest", f"{df[keyword].mean():.2f}")
                with col2:
                    st.metric("Median Interest", f"{df[keyword].median():.2f}")
                with col3:
                    st.metric("Max Interest", f"{df[keyword].max():.2f}")
                with col4:
                    st.metric("Std Deviation", f"{df[keyword].std():.2f}")
                
                # Peak date
                peak_idx = df[keyword].idxmax()
                peak_value = df.loc[peak_idx, keyword]
                st.info(f"🏆 Peak Date: {peak_idx.strftime('%Y-%m-%d')} with interest score of {peak_value}")
                
                # Growth rate
                if len(df) > 1:
                    first_value = df[keyword].iloc[0]
                    last_value = df[keyword].iloc[-1]
                    if first_value != 0:
                        growth_rate = ((last_value - first_value) / first_value) * 100
                        st.metric("Overall Growth Rate", f"{growth_rate:.2f}%")
                
                st.divider()
    
    # Tab 3: Regional Interest
    with tab3:
        st.header("Regional Interest")
        
        if st.session_state.regional_interest is not None and not st.session_state.regional_interest.empty:
            for keyword in keywords:
                if keyword in st.session_state.regional_interest.columns:
                    st.subheader(f"🌍 {keyword}")
                    
                    top_regions = st.session_state.regional_interest[keyword].sort_values(ascending=False).head(15)
                    
                    fig, ax = plt.subplots(figsize=(12, 8))
                    colors = sns.color_palette("viridis", len(top_regions))
                    bars = ax.barh(range(len(top_regions)), top_regions.values, color=colors)
                    ax.set_yticks(range(len(top_regions)))
                    ax.set_yticklabels(top_regions.index)
                    ax.set_xlabel('Search Interest', fontsize=12)
                    ax.set_ylabel('Country', fontsize=12)
                    ax.set_title(f'Top 15 Countries by Search Interest', fontsize=14, fontweight='bold')
                    ax.invert_yaxis()
                    
                    for i, bar in enumerate(bars):
                        width = bar.get_width()
                        ax.text(width, bar.get_y() + bar.get_height()/2, 
                               f'{width:.0f}', ha='left', va='center', fontsize=9)
                    
                    plt.tight_layout()
                    st.pyplot(fig)
                    
                    st.divider()
        else:
            st.info("No regional data available.")
    
    # Tab 4: Related Queries
    with tab4:
        st.header("Related Queries")
        
        if st.session_state.related_queries:
            for keyword in keywords:
                if keyword in st.session_state.related_queries:
                    st.subheader(f"🔗 {keyword}")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.write("**Top Queries**")
                        top_queries = st.session_state.related_queries[keyword]['top']
                        if top_queries is not None and not top_queries.empty:
                            st.dataframe(top_queries.head(10), use_container_width=True)
                        else:
                            st.info("No data available")
                    
                    with col2:
                        st.write("**Rising Queries**")
                        rising_queries = st.session_state.related_queries[keyword]['rising']
                        if rising_queries is not None and not rising_queries.empty:
                            st.dataframe(rising_queries.head(10), use_container_width=True)
                        else:
                            st.info("No data available")
                    
                    st.divider()
        else:
            st.info("No related queries data available.")

else:
    # Welcome message
    st.info("👈 Enter your search parameters in the sidebar and click 'Fetch Data' to begin analysis.")
    
    st.markdown("""
    ### 🎯 How to Use This Dashboard
    
    1. **Enter Keywords**: Type one or more keywords separated by commas
    2. **Select Timeframe**: Choose the time period for analysis
    3. **Enter Region**: Leave empty for worldwide or enter a country code (US, IN, GB, etc.)
    4. **Click Fetch Data**: The dashboard will retrieve and visualize the data
    
    ### 📊 What You'll Get
    
    - **Trends Tab**: Interactive line charts showing search interest over time
    - **Statistics Tab**: Key metrics including mean, median, peak dates, and growth rates
    - **Regional Tab**: Geographic breakdown of search interest by country
    - **Related Queries Tab**: Discover what else people are searching for
    
    ### 💡 Example Keywords to Try
    
    - Artificial Intelligence
    - Python programming
    - Machine Learning
    - Cryptocurrency
    - Climate Change
    """)

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("### 📚 About")
st.sidebar.info("""
This dashboard uses the Google Trends API to analyze search interest data.
Built with Streamlit, Pandas, and Matplotlib.
""")

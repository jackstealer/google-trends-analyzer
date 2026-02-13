# Google Search Analysis using Python and Google Trends API
# A comprehensive project for analyzing search trends with EDA and visualization

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pytrends.request import TrendReq
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set visualization style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

class GoogleTrendsAnalyzer:
    """
    A class to analyze Google Trends data with comprehensive EDA and visualization.
    """
    
    def __init__(self):
        """Initialize the Google Trends API connection."""
        print("🔗 Connecting to Google Trends API...")
        try:
            # Simple initialization without retry parameters that cause issues
            self.pytrends = TrendReq(hl='en-US', tz=360)
            self.interest_over_time_df = None
            self.related_queries = None
            self.related_topics = None
            self.regional_interest = None
            
            # Create necessary directories
            os.makedirs('data', exist_ok=True)
            os.makedirs('outputs', exist_ok=True)
            print("✅ Connected successfully!\n")
        except Exception as e:
            print(f"❌ Error during initialization: {e}")
            print("Please check your internet connection and try again.")
            raise
    
    def get_user_input(self):
        """
        Get search parameters from user.
        
        Returns:
            tuple: keywords list, timeframe, and region
        """
        print("=" * 60)
        print("📊 GOOGLE TRENDS SEARCH ANALYSIS")
        print("=" * 60)
        
        # Get keywords
        keywords_input = input("\n🔍 Enter keyword(s) (comma-separated for multiple): ").strip()
        keywords = [k.strip() for k in keywords_input.split(',')]
        
        # Get timeframe
        print("\n⏰ Timeframe options:")
        print("  - 'today 1-m' (last month)")
        print("  - 'today 3-m' (last 3 months)")
        print("  - 'today 12-m' (last year)")
        print("  - 'today 5-y' (last 5 years)")
        print("  - 'all' (2004-present)")
        timeframe = input("Enter timeframe [default: today 12-m]: ").strip() or "today 12-m"
        
        # Get region
        print("\n🌍 Region options:")
        print("  - '' (worldwide)")
        print("  - 'US' (United States)")
        print("  - 'IN' (India)")
        print("  - 'GB' (United Kingdom)")
        region = input("Enter region code [default: '' for worldwide]: ").strip()
        
        return keywords, timeframe, region

    
    def fetch_data(self, keywords, timeframe='today 12-m', geo=''):
        """
        Fetch all available data from Google Trends.
        
        Args:
            keywords (list): List of search keywords
            timeframe (str): Time period for analysis
            geo (str): Geographic location code
        """
        print(f"\n📥 Fetching data for: {', '.join(keywords)}")
        print(f"   Timeframe: {timeframe}")
        print(f"   Region: {geo if geo else 'Worldwide'}")
        
        try:
            # Build payload
            self.pytrends.build_payload(keywords, cat=0, timeframe=timeframe, geo=geo, gprop='')
            
            # Fetch interest over time
            print("\n⏳ Fetching interest over time...")
            self.interest_over_time_df = self.pytrends.interest_over_time()
            
            if self.interest_over_time_df is None or self.interest_over_time_df.empty:
                print("⚠️  No interest over time data available for these keywords.")
                print("   Try different keywords, timeframe, or region.")
                return
            
            # Fetch related queries
            print("⏳ Fetching related queries...")
            try:
                self.related_queries = self.pytrends.related_queries()
            except Exception as e:
                print(f"   ⚠️  Could not fetch related queries: {e}")
                self.related_queries = None
            
            # Fetch related topics
            print("⏳ Fetching related topics...")
            try:
                self.related_topics = self.pytrends.related_topics()
            except Exception as e:
                print(f"   ⚠️  Could not fetch related topics: {e}")
                self.related_topics = None
            
            # Fetch regional interest
            print("⏳ Fetching regional interest...")
            try:
                self.regional_interest = self.pytrends.interest_by_region(resolution='COUNTRY', inc_low_vol=True, inc_geo_code=False)
            except Exception as e:
                print(f"   ⚠️  Could not fetch regional interest: {e}")
                self.regional_interest = None
            
            print("✅ Data fetched successfully!\n")
            
        except Exception as e:
            print(f"❌ Error fetching data: {e}")
            print("\nPossible reasons:")
            print("  - Rate limit reached (wait a few minutes)")
            print("  - Internet connection issue")
            print("  - Invalid keyword or parameters")
            print("  - Google Trends service temporarily unavailable")
            raise
    
    def clean_data(self):
        """
        Clean and preprocess the fetched data.
        """
        print("🧹 Cleaning data...")
        
        if self.interest_over_time_df is not None and not self.interest_over_time_df.empty:
            # Remove 'isPartial' column if present
            if 'isPartial' in self.interest_over_time_df.columns:
                self.interest_over_time_df = self.interest_over_time_df.drop('isPartial', axis=1)
            
            # Reset index to make date a column
            self.interest_over_time_df = self.interest_over_time_df.reset_index()
            
            # Ensure date column is datetime
            self.interest_over_time_df['date'] = pd.to_datetime(self.interest_over_time_df['date'])
            
            # Handle missing values
            self.interest_over_time_df = self.interest_over_time_df.fillna(0)
            
            # Check for outliers using IQR method
            for col in self.interest_over_time_df.columns:
                if col != 'date' and self.interest_over_time_df[col].dtype in ['int64', 'float64']:
                    Q1 = self.interest_over_time_df[col].quantile(0.25)
                    Q3 = self.interest_over_time_df[col].quantile(0.75)
                    IQR = Q3 - Q1
                    outliers = ((self.interest_over_time_df[col] < (Q1 - 1.5 * IQR)) | 
                               (self.interest_over_time_df[col] > (Q3 + 1.5 * IQR))).sum()
                    if outliers > 0:
                        print(f"   ⚠️  Found {outliers} outliers in '{col}'")
            
            print("✅ Data cleaned successfully!\n")
        else:
            print("⚠️  No data to clean.\n")
    
    def save_data(self):
        """
        Save raw and cleaned data to CSV files.
        """
        print("💾 Saving data to CSV files...")
        
        if self.interest_over_time_df is not None and not self.interest_over_time_df.empty:
            # Save cleaned data
            self.interest_over_time_df.to_csv('data/cleaned_data.csv', index=False)
            print("   ✅ Saved: data/cleaned_data.csv")
        
        if self.regional_interest is not None and not self.regional_interest.empty:
            # Save regional data
            self.regional_interest.to_csv('data/regional_interest.csv')
            print("   ✅ Saved: data/regional_interest.csv")
        
        print()

    
    def perform_eda(self):
        """
        Perform comprehensive Exploratory Data Analysis.
        """
        print("=" * 60)
        print("📊 EXPLORATORY DATA ANALYSIS")
        print("=" * 60)
        
        if self.interest_over_time_df is None or self.interest_over_time_df.empty:
            print("⚠️  No data available for analysis.\n")
            return
        
        df = self.interest_over_time_df.copy()
        keywords = [col for col in df.columns if col != 'date']
        
        for keyword in keywords:
            print(f"\n🔍 Analysis for: '{keyword}'")
            print("-" * 60)
            
            # Basic statistics
            print(f"   📈 Mean Interest: {df[keyword].mean():.2f}")
            print(f"   📊 Median Interest: {df[keyword].median():.2f}")
            print(f"   📉 Min Interest: {df[keyword].min():.2f}")
            print(f"   📈 Max Interest: {df[keyword].max():.2f}")
            print(f"   📏 Std Deviation: {df[keyword].std():.2f}")
            
            # Peak search date
            peak_idx = df[keyword].idxmax()
            peak_date = df.loc[peak_idx, 'date']
            peak_value = df.loc[peak_idx, keyword]
            print(f"   🏆 Peak Date: {peak_date.strftime('%Y-%m-%d')} (Interest: {peak_value})")
            
            # Calculate moving averages
            df[f'{keyword}_MA7'] = df[keyword].rolling(window=7, min_periods=1).mean()
            df[f'{keyword}_MA30'] = df[keyword].rolling(window=30, min_periods=1).mean()
            
            # Growth rate (percentage change)
            if len(df) > 1:
                first_value = df[keyword].iloc[0]
                last_value = df[keyword].iloc[-1]
                if first_value != 0:
                    growth_rate = ((last_value - first_value) / first_value) * 100
                    print(f"   📊 Overall Growth Rate: {growth_rate:.2f}%")
        
        # Update the dataframe with moving averages
        self.interest_over_time_df = df
        
        # Display top related queries
        if self.related_queries:
            print("\n" + "=" * 60)
            print("🔗 TOP RELATED QUERIES")
            print("=" * 60)
            for keyword in keywords:
                if keyword in self.related_queries:
                    print(f"\n📌 Related to '{keyword}':")
                    top_queries = self.related_queries[keyword]['top']
                    if top_queries is not None and not top_queries.empty:
                        print(top_queries.head(5).to_string(index=False))
                    else:
                        print("   No data available")
        
        print("\n")

    
    def create_visualizations(self):
        """
        Create comprehensive visualizations of the trend data.
        """
        print("=" * 60)
        print("🎨 CREATING VISUALIZATIONS")
        print("=" * 60)
        
        if self.interest_over_time_df is None or self.interest_over_time_df.empty:
            print("⚠️  No data available for visualization.\n")
            return
        
        df = self.interest_over_time_df.copy()
        keywords = [col for col in df.columns if col != 'date' and not col.endswith('_MA7') and not col.endswith('_MA30')]
        
        # 1. Line chart for search trends
        print("\n📈 Creating trend line chart...")
        plt.figure(figsize=(14, 7))
        for keyword in keywords:
            plt.plot(df['date'], df[keyword], marker='o', markersize=3, linewidth=2, label=keyword)
        plt.title('Google Trends: Interest Over Time', fontsize=16, fontweight='bold')
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Search Interest (0-100)', fontsize=12)
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('outputs/trend_plot.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("   ✅ Saved: outputs/trend_plot.png")
        
        # 2. Line chart with moving averages
        if len(keywords) == 1:
            keyword = keywords[0]
            print("\n📊 Creating moving average chart...")
            plt.figure(figsize=(14, 7))
            plt.plot(df['date'], df[keyword], label='Actual', linewidth=2, alpha=0.7)
            plt.plot(df['date'], df[f'{keyword}_MA7'], label='7-Day MA', linewidth=2, linestyle='--')
            plt.plot(df['date'], df[f'{keyword}_MA30'], label='30-Day MA', linewidth=2, linestyle='--')
            plt.title(f'Search Trend with Moving Averages: {keyword}', fontsize=16, fontweight='bold')
            plt.xlabel('Date', fontsize=12)
            plt.ylabel('Search Interest (0-100)', fontsize=12)
            plt.legend(fontsize=10)
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.savefig('outputs/moving_average_plot.png', dpi=300, bbox_inches='tight')
            plt.close()
            print("   ✅ Saved: outputs/moving_average_plot.png")
        
        # 3. Regional interest bar chart
        if self.regional_interest is not None and not self.regional_interest.empty:
            print("\n🌍 Creating regional interest chart...")
            for keyword in keywords:
                if keyword in self.regional_interest.columns:
                    top_regions = self.regional_interest[keyword].sort_values(ascending=False).head(15)
                    
                    plt.figure(figsize=(12, 8))
                    colors = sns.color_palette("viridis", len(top_regions))
                    bars = plt.barh(range(len(top_regions)), top_regions.values, color=colors)
                    plt.yticks(range(len(top_regions)), top_regions.index)
                    plt.xlabel('Search Interest', fontsize=12)
                    plt.ylabel('Country', fontsize=12)
                    plt.title(f'Top 15 Countries by Search Interest: {keyword}', fontsize=16, fontweight='bold')
                    plt.gca().invert_yaxis()
                    
                    # Add value labels on bars
                    for i, bar in enumerate(bars):
                        width = bar.get_width()
                        plt.text(width, bar.get_y() + bar.get_height()/2, 
                                f'{width:.0f}', ha='left', va='center', fontsize=9)
                    
                    plt.tight_layout()
                    plt.savefig(f'outputs/region_plot_{keyword.replace(" ", "_")}.png', dpi=300, bbox_inches='tight')
                    plt.close()
                    print(f"   ✅ Saved: outputs/region_plot_{keyword.replace(' ', '_')}.png")
        
        # 4. Related queries bar chart
        if self.related_queries:
            print("\n🔗 Creating related queries chart...")
            for keyword in keywords:
                if keyword in self.related_queries:
                    top_queries = self.related_queries[keyword]['top']
                    if top_queries is not None and not top_queries.empty and len(top_queries) > 0:
                        top_10 = top_queries.head(10)
                        
                        plt.figure(figsize=(12, 8))
                        colors = sns.color_palette("coolwarm", len(top_10))
                        bars = plt.barh(range(len(top_10)), top_10['value'].values, color=colors)
                        plt.yticks(range(len(top_10)), top_10['query'].values)
                        plt.xlabel('Relative Interest', fontsize=12)
                        plt.ylabel('Query', fontsize=12)
                        plt.title(f'Top 10 Related Queries: {keyword}', fontsize=16, fontweight='bold')
                        plt.gca().invert_yaxis()
                        
                        # Add value labels
                        for i, bar in enumerate(bars):
                            width = bar.get_width()
                            plt.text(width, bar.get_y() + bar.get_height()/2, 
                                    f'{width:.0f}', ha='left', va='center', fontsize=9)
                        
                        plt.tight_layout()
                        plt.savefig(f'outputs/related_queries_{keyword.replace(" ", "_")}.png', dpi=300, bbox_inches='tight')
                        plt.close()
                        print(f"   ✅ Saved: outputs/related_queries_{keyword.replace(' ', '_')}.png")
        
        # 5. Heatmap for multiple keywords
        if len(keywords) > 1:
            print("\n🔥 Creating correlation heatmap...")
            correlation_data = df[keywords].corr()
            
            plt.figure(figsize=(10, 8))
            sns.heatmap(correlation_data, annot=True, cmap='coolwarm', center=0, 
                       square=True, linewidths=1, cbar_kws={"shrink": 0.8})
            plt.title('Keyword Search Interest Correlation', fontsize=16, fontweight='bold')
            plt.tight_layout()
            plt.savefig('outputs/correlation_heatmap.png', dpi=300, bbox_inches='tight')
            plt.close()
            print("   ✅ Saved: outputs/correlation_heatmap.png")
        
        print("\n✅ All visualizations created successfully!\n")

    
    def simple_forecast(self, keyword, days=30):
        """
        Perform simple linear regression forecasting.
        
        Args:
            keyword (str): Keyword to forecast
            days (int): Number of days to forecast
        """
        from sklearn.linear_model import LinearRegression
        
        print(f"\n🔮 Creating {days}-day forecast for '{keyword}'...")
        
        if self.interest_over_time_df is None or self.interest_over_time_df.empty:
            print("⚠️  No data available for forecasting.\n")
            return
        
        df = self.interest_over_time_df.copy()
        
        if keyword not in df.columns:
            print(f"⚠️  Keyword '{keyword}' not found in data.\n")
            return
        
        # Prepare data
        df['days_since_start'] = (df['date'] - df['date'].min()).dt.days
        X = df[['days_since_start']].values
        y = df[keyword].values
        
        # Train model
        model = LinearRegression()
        model.fit(X, y)
        
        # Make predictions
        last_day = df['days_since_start'].max()
        future_days = np.array([[last_day + i] for i in range(1, days + 1)])
        predictions = model.predict(future_days)
        
        # Create future dates
        last_date = df['date'].max()
        future_dates = pd.date_range(start=last_date + pd.Timedelta(days=1), periods=days)
        
        # Visualize
        plt.figure(figsize=(14, 7))
        plt.plot(df['date'], df[keyword], label='Historical Data', linewidth=2, marker='o', markersize=3)
        plt.plot(future_dates, predictions, label=f'{days}-Day Forecast', 
                linewidth=2, linestyle='--', marker='s', markersize=4, color='red')
        plt.axvline(x=last_date, color='gray', linestyle=':', linewidth=2, label='Forecast Start')
        plt.title(f'Search Trend Forecast: {keyword}', fontsize=16, fontweight='bold')
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Search Interest (0-100)', fontsize=12)
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f'outputs/forecast_{keyword.replace(" ", "_")}.png', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"   ✅ Saved: outputs/forecast_{keyword.replace(' ', '_')}.png")
        print(f"   📊 R² Score: {model.score(X, y):.4f}\n")
    
    def run_analysis(self):
        """
        Main method to run the complete analysis pipeline.
        """
        try:
            # Step 1: Get user input
            keywords, timeframe, region = self.get_user_input()
            
            # Step 2: Fetch data
            self.fetch_data(keywords, timeframe, region)
            
            # Step 3: Clean data
            self.clean_data()
            
            # Step 4: Save data
            self.save_data()
            
            # Step 5: Perform EDA
            self.perform_eda()
            
            # Step 6: Create visualizations
            self.create_visualizations()
            
            # Step 7: Optional forecasting
            print("=" * 60)
            print("🔮 FORECASTING (BONUS)")
            print("=" * 60)
            forecast_choice = input("\nWould you like to create a forecast? (yes/no): ").strip().lower()
            
            if forecast_choice in ['yes', 'y']:
                keyword_to_forecast = keywords[0] if len(keywords) == 1 else input(f"Enter keyword to forecast from {keywords}: ").strip()
                days = input("Enter number of days to forecast [default: 30]: ").strip()
                days = int(days) if days.isdigit() else 30
                self.simple_forecast(keyword_to_forecast, days)
            
            # Summary
            print("=" * 60)
            print("✅ ANALYSIS COMPLETE!")
            print("=" * 60)
            print("\n📁 Output Files:")
            print("   📊 Data: data/cleaned_data.csv")
            print("   📊 Data: data/regional_interest.csv")
            print("   📈 Visualizations: outputs/*.png")
            print("\n🎉 Thank you for using Google Trends Analyzer!\n")
            
        except KeyboardInterrupt:
            print("\n\n⚠️  Analysis interrupted by user.\n")
        except Exception as e:
            print(f"\n❌ An error occurred: {e}\n")
            raise


def main():
    """
    Main entry point of the application.
    """
    analyzer = GoogleTrendsAnalyzer()
    analyzer.run_analysis()


if __name__ == "__main__":
    main()

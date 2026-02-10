import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import random

# Page configuration
st.set_page_config(
    page_title="Digital Marketing Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Modern Professional Theme
st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Poppins:wght@600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main Header */
    .main-header {
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
        font-family: 'Poppins', sans-serif;
    }
    
    /* Metric Cards Enhanced */
    .metric-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.07), 0 2px 4px rgba(0,0,0,0.05);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 12px rgba(0,0,0,0.1);
    }
    
    /* Insight Box - Blue Theme */
    .insight-box {
        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 5px solid #2196f3;
        margin: 1rem 0;
        box-shadow: 0 3px 10px rgba(33, 150, 243, 0.2);
        transition: all 0.3s ease;
    }
    
    .insight-box:hover {
        box-shadow: 0 5px 15px rgba(33, 150, 243, 0.3);
    }
    
    /* Recommendation Box - Orange Theme */
    .recommendation-box {
        background: linear-gradient(135deg, #fff3e0 0%, #ffe0b2 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 5px solid #ff9800;
        margin: 1rem 0;
        box-shadow: 0 3px 10px rgba(255, 152, 0, 0.2);
        transition: all 0.3s ease;
    }
    
    .recommendation-box:hover {
        box-shadow: 0 5px 15px rgba(255, 152, 0, 0.3);
    }
    
    /* Platform Color Themes */
    .platform-facebook {
        border-left: 5px solid #1877f2;
        background: linear-gradient(135deg, #e7f3ff 0%, #c3ddff 100%);
    }
    
    .platform-instagram {
        border-left: 5px solid #e4405f;
        background: linear-gradient(135deg, #ffeef3 0%, #ffd0dc 100%);
    }
    
    .platform-tiktok {
        border-left: 5px solid #000000;
        background: linear-gradient(135deg, #f0f0f0 0%, #d9d9d9 100%);
    }
    
    .platform-youtube {
        border-left: 5px solid #ff0000;
        background: linear-gradient(135deg, #ffe6e6 0%, #ffcccc 100%);
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #2c3e50 0%, #34495e 100%);
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #ecf0f1;
    }
    
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3 {
        color: #ffffff;
        font-family: 'Poppins', sans-serif;
    }
    
    /* Hide default streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Button Styling - Rounded with Better Colors */
    .stButton button {
        border-radius: 25px !important;
        padding: 0.6rem 1.5rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        border: none !important;
        font-family: 'Inter', sans-serif !important;
    }
    
    .stButton button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2) !important;
    }
    
    /* Primary Button */
    .stButton button[kind="primary"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
    }
    
    /* Secondary Button */
    .stButton button[kind="secondary"] {
        background: rgba(255, 255, 255, 0.1) !important;
        color: #ecf0f1 !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
    }
    
    /* Expander Styling */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.05) !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        color: #ffffff !important;
        font-family: 'Poppins', sans-serif !important;
    }
    
    .streamlit-expanderHeader:hover {
        background: rgba(255, 255, 255, 0.1) !important;
    }
    
    /* Metric Container Styling */
    [data-testid="stMetricValue"] {
        font-size: 1.8rem;
        font-weight: 700;
        color: #2c3e50;
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 0.95rem;
        font-weight: 600;
        color: #546e7a;
    }
    
    /* Dataframe Styling */
    [data-testid="stDataFrame"] {
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    /* Info Box Custom */
    .stAlert {
        border-radius: 10px;
        border-left-width: 5px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    /* Subheader Styling */
    h2, h3 {
        font-family: 'Poppins', sans-serif;
        color: #2c3e50;
        font-weight: 600;
    }
    
    /* Chart Container */
    .js-plotly-plot {
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    
    /* Success/Warning Colors */
    .metric-good {
        color: #4caf50;
    }
    
    .metric-warning {
        color: #ff9800;
    }
    
    .metric-bad {
        color: #f44336;
    }
    </style>
""", unsafe_allow_html=True)

# Generate keyword research data
@st.cache_data
def generate_keyword_data(keyword):
    """Generate mock keyword research data similar to Google Keyword Planner"""
    
    # Base volume based on keyword length and common patterns
    base_volume = random.randint(1000, 100000)
    
    # Generate main keyword data
    keyword_data = {
        'keyword': keyword.lower(),
        'avg_monthly_searches': base_volume,
        'competition': random.choice(['Low', 'Medium', 'High']),
        'bid_low': round(random.uniform(0.50, 3.00), 2),
        'bid_high': round(random.uniform(4.00, 15.00), 2),
    }
    
    # Adjust bid based on competition
    if keyword_data['competition'] == 'High':
        keyword_data['bid_low'] = round(keyword_data['bid_low'] * 1.5, 2)
        keyword_data['bid_high'] = round(keyword_data['bid_high'] * 1.8, 2)
    elif keyword_data['competition'] == 'Low':
        keyword_data['bid_low'] = round(keyword_data['bid_low'] * 0.6, 2)
        keyword_data['bid_high'] = round(keyword_data['bid_high'] * 0.7, 2)
    
    return keyword_data

@st.cache_data
def generate_related_keywords(main_keyword, num_keywords=15):
    """Generate related keywords with their metrics"""
    
    related_keywords = []
    
    # Common modifiers for related keywords
    prefixes = ['best', 'cheap', 'buy', 'online', 'top', 'affordable', 'quality', 'premium']
    suffixes = ['online', 'Malaysia', 'near me', 'price', 'review', 'shop', 'store', 'service']
    question_words = ['how to', 'what is', 'where to', 'why', 'when to']
    
    # Generate variations
    for i in range(num_keywords):
        variation_type = random.choice(['prefix', 'suffix', 'question', 'long_tail'])
        
        if variation_type == 'prefix':
            variant = f"{random.choice(prefixes)} {main_keyword}"
        elif variation_type == 'suffix':
            variant = f"{main_keyword} {random.choice(suffixes)}"
        elif variation_type == 'question':
            variant = f"{random.choice(question_words)} {main_keyword}"
        else:
            variant = f"{random.choice(prefixes)} {main_keyword} {random.choice(suffixes)}"
        
        # Generate metrics for each variant
        base_volume = random.randint(100, 50000)
        competition = random.choice(['Low', 'Medium', 'High'])
        
        related_keywords.append({
            'Keyword': variant,
            'Avg Monthly Searches': base_volume,
            'Competition': competition,
            'Bid (Low)': round(random.uniform(0.30, 2.50), 2),
            'Bid (High)': round(random.uniform(3.00, 12.00), 2)
        })
    
    # Sort by search volume
    related_keywords = sorted(related_keywords, key=lambda x: x['Avg Monthly Searches'], reverse=True)
    
    return pd.DataFrame(related_keywords)

@st.cache_data
def generate_keyword_trends(keyword, months=12):
    """Generate monthly search trend data for a keyword"""
    
    dates = [(datetime.now() - timedelta(days=30*i)).strftime('%b %Y') for i in range(months)]
    dates.reverse()
    
    # Generate trend with some seasonality
    base_volume = random.randint(5000, 50000)
    trend_data = []
    
    for i, date in enumerate(dates):
        # Add seasonality and random variation
        seasonal_factor = 1 + 0.3 * np.sin(i * np.pi / 6)
        volume = int(base_volume * seasonal_factor * random.uniform(0.8, 1.2))
        trend_data.append({
            'Month': date,
            'Search Volume': volume
        })
    
    return pd.DataFrame(trend_data)

@st.cache_data
def generate_topic_clusters(main_keyword):
    """Generate topic clusters related to the main keyword"""
    
    topics = [
        f"{main_keyword} tutorials",
        f"{main_keyword} reviews",
        f"{main_keyword} comparison",
        f"{main_keyword} pricing",
        f"{main_keyword} alternatives",
        f"how to use {main_keyword}",
        f"{main_keyword} benefits",
        f"{main_keyword} features"
    ]
    
    clusters = []
    for topic in topics:
        clusters.append({
            'Topic': topic,
            'Keywords Count': random.randint(5, 50),
            'Total Volume': random.randint(1000, 100000),
            'Avg Competition': random.choice(['Low', 'Medium', 'High'])
        })
    
    return pd.DataFrame(clusters)

# Generate mock data
@st.cache_data
def generate_mock_data(category, platform, num_records=1000):
    """Generate comprehensive mock data for branding or digital ads"""
    
    # Date range for the data
    end_date = datetime.now()
    start_date = end_date - timedelta(days=90)
    dates = pd.date_range(start=start_date, end=end_date, periods=num_records)
    
    if category == "Branding":
        # Organic metrics
        impressions = np.random.randint(7000, 150000, num_records)
        reach = np.random.randint(5000, 100000, num_records)
        
        # Ensure impressions >= reach (impressions can't be less than reach)
        impressions = np.maximum(impressions, reach)
        
        data = {
            'Date': dates,
            'Platform': [platform] * num_records,
            'Content_ID': [f'{platform}_content_{i}' for i in range(num_records)],
            'Content_Type': np.random.choice(['Video', 'Image', 'Carousel', 'Story', 'Reel'], num_records),
            'Reach': reach,
            'Impressions': impressions,
            'Engagement': np.random.randint(200, 10000, num_records),
            'Likes': np.random.randint(100, 8000, num_records),
            'Comments': np.random.randint(10, 500, num_records),
            'Shares': np.random.randint(5, 300, num_records),
            'Saves': np.random.randint(20, 1000, num_records),
            'Views': np.random.randint(1000, 200000, num_records),
            'Follower_Growth': np.random.randint(-10, 200, num_records),
            'Followers': np.random.randint(10000, 500000, num_records),  # Total followers per content/date
            'Profile_Visits': np.random.randint(50, 2000, num_records),
            'Website_Clicks': np.random.randint(10, 500, num_records),
        }
    else:  # Digital Ads
        # Paid metrics
        clicks = np.random.randint(100, 5000, num_records)
        conversions = np.random.randint(5, 200, num_records)
        spend = np.random.uniform(100, 5000, num_records).round(2)
        revenue = np.random.uniform(500, 20000, num_records).round(2)
        
        # Outbound Clicks (subset of total clicks - clicks to landing page)
        outbound_clicks = (clicks * np.random.uniform(0.6, 0.9, num_records)).astype(int)
        
        # LP Views (subset of outbound clicks - actual landing page loads)
        lp_views = (outbound_clicks * np.random.uniform(0.7, 0.95, num_records)).astype(int)
        
        data = {
            'Date': dates,
            'Platform': [platform] * num_records,
            'Campaign_ID': [f'{platform}_campaign_{i}' for i in range(num_records)],
            'Ad_Type': np.random.choice(['Video Ad', 'Image Ad', 'Carousel Ad', 'Story Ad'], num_records),
            'Impressions': np.random.randint(10000, 500000, num_records),
            'Clicks': clicks,
            'Outbound_Clicks': outbound_clicks,
            'LP_Views': lp_views,
            'Spend': spend,
            'Conversions': conversions,
            'Revenue': revenue,
            'CPM': np.random.uniform(5, 50, num_records).round(2),
            'CPC': np.random.uniform(0.5, 10, num_records).round(2),
            'CPA': np.random.uniform(10, 200, num_records).round(2),
            'CTR': np.random.uniform(0.5, 8, num_records).round(2),
            'Conversion_Rate': np.random.uniform(1, 15, num_records).round(2),
        }
    
    df = pd.DataFrame(data)
    
    # Calculate additional metrics
    if category == "Branding":
        df['Engagement_Rate'] = ((df['Engagement'] / df['Reach']) * 100).round(2)
        df['Frequency'] = (df['Impressions'] / df['Reach']).round(2)  # How many times average person saw the content
        df['Video_Completion_Rate'] = np.random.uniform(30, 95, num_records).round(2)
    else:
        df['ROAS'] = (df['Revenue'] / df['Spend']).round(2)
        df['AOV'] = (df['Revenue'] / df['Conversions']).round(2)  # Average Order Value
        df['Cost_Per_Result'] = (df['Spend'] / df['Conversions']).round(2)
    
    return df

@st.cache_data
def generate_demographic_data(platform):
    """Generate demographic data for audience analysis"""
    
    # Age groups
    age_data = pd.DataFrame({
        'Age_Group': ['13-17', '18-24', '25-34', '35-44', '45-54', '55-64', '65+'],
        'Percentage': np.random.dirichlet(np.ones(7)) * 100
    })
    age_data['Percentage'] = age_data['Percentage'].round(2)
    
    # Gender
    gender_data = pd.DataFrame({
        'Gender': ['Male', 'Female', 'Other'],
        'Percentage': np.random.dirichlet(np.ones(3)) * 100
    })
    gender_data['Percentage'] = gender_data['Percentage'].round(2)
    
    # Income level
    income_data = pd.DataFrame({
        'Income_Level': ['< RM 3,000', 'RM 3,000 - RM 6,000', 'RM 6,000 - RM 10,000', 
                        'RM 10,000 - RM 15,000', '> RM 15,000'],
        'Percentage': np.random.dirichlet(np.ones(5)) * 100
    })
    income_data['Percentage'] = income_data['Percentage'].round(2)
    
    # Device usage
    device_data = pd.DataFrame({
        'Device': ['Mobile', 'Desktop', 'Tablet'],
        'Percentage': np.random.dirichlet(np.ones(3)) * 100
    })
    device_data['Percentage'] = device_data['Percentage'].round(2)
    
    return {
        'age': age_data,
        'gender': gender_data,
        'income': income_data,
        'device': device_data
    }

@st.cache_data
def generate_geographic_data(platform):
    """Generate geographic data for audience analysis"""
    
    # Malaysian states
    states = ['Kuala Lumpur', 'Selangor', 'Johor', 'Penang', 'Perak', 'Sabah', 
              'Sarawak', 'Kedah', 'Kelantan', 'Terengganu', 'Pahang', 'Melaka', 
              'Negeri Sembilan', 'Perlis', 'Putrajaya', 'Labuan']
    
    # Generate state distribution
    state_percentages = np.random.dirichlet(np.ones(len(states))) * 100
    
    geo_data = pd.DataFrame({
        'State': states,
        'Percentage': state_percentages,
        'Users': (state_percentages * np.random.randint(100000, 500000) / 100).astype(int)
    })
    geo_data['Percentage'] = geo_data['Percentage'].round(2)
    geo_data = geo_data.sort_values('Percentage', ascending=False)
    
    # City data (top cities)
    cities_data = pd.DataFrame({
        'City': ['Kuala Lumpur', 'Petaling Jaya', 'Johor Bahru', 'Georgetown', 'Ipoh', 
                'Shah Alam', 'Kota Kinabalu', 'Kuching', 'Malacca City', 'Subang Jaya'],
        'Percentage': np.random.dirichlet(np.ones(10)) * 100
    })
    cities_data['Percentage'] = cities_data['Percentage'].round(2)
    cities_data = cities_data.sort_values('Percentage', ascending=False)
    
    # Urban vs Rural
    urban_rural_data = pd.DataFrame({
        'Area_Type': ['Urban', 'Suburban', 'Rural'],
        'Percentage': np.random.dirichlet(np.ones(3)) * 100
    })
    urban_rural_data['Percentage'] = urban_rural_data['Percentage'].round(2)
    
    return {
        'states': geo_data,
        'cities': cities_data,
        'urban_rural': urban_rural_data
    }

def generate_ai_insights(df, category, platform):
    """Generate AI-powered insights based on data analysis"""
    
    insights = []
    recommendations = []
    
    if category == "Branding":
        # Calculate key metrics
        avg_engagement_rate = df['Engagement_Rate'].mean()
        avg_reach = df['Reach'].mean()
        avg_frequency = df['Frequency'].mean()
        total_impressions = df['Impressions'].sum()
        total_reach = df['Reach'].sum()
        total_followers = df['Followers'].max()
        total_likes = df['Likes'].sum()
        total_comments = df['Comments'].sum()
        total_shares = df['Shares'].sum()
        total_views = df['Views'].sum()
        total_website_clicks = df['Website_Clicks'].sum()
        
        best_content_type = df.groupby('Content_Type')['Engagement_Rate'].mean().idxmax()
        best_content_engagement = df.groupby('Content_Type')['Engagement_Rate'].mean().max()
        
        # Trend analysis
        df_sorted = df.sort_values('Date')
        recent_engagement = df_sorted.tail(100)['Engagement_Rate'].mean()
        older_engagement = df_sorted.head(100)['Engagement_Rate'].mean()
        trend = "increasing" if recent_engagement > older_engagement else "decreasing"
        trend_percent = abs(((recent_engagement - older_engagement) / older_engagement) * 100)
        
        # Generate insights
        insights.append(f"📊 **Average Engagement Rate**: {avg_engagement_rate:.2f}% on {platform}")
        insights.append(f"📈 **Trend**: Engagement rate {trend} by {trend_percent:.1f}% over the last 90 days")
        insights.append(f"🎯 **Best Performing Content**: {best_content_type} with {best_content_engagement:.2f}% engagement rate")
        insights.append(f"👥 **Total Reach**: {total_reach:,.0f} | **Followers**: {total_followers:,.0f}")
        insights.append(f"🔄 **Frequency**: {avg_frequency:.2f}x - each user saw content an average of {avg_frequency:.2f} times")
        insights.append(f"💬 **Engagement Breakdown**: {total_likes:,} likes, {total_comments:,} comments, {total_shares:,} shares")
        
        # Generate recommendations
        if avg_engagement_rate < 3:
            recommendations.append("⚠️ Low engagement rate. Try to increase audience interaction with stronger questions and call-to-actions")
        
        recommendations.append(f"✅ Focus on '{best_content_type}' content type as it shows the best performance")
        
        if avg_frequency > 3:
            recommendations.append(f"🔄 High frequency ({avg_frequency:.2f}x) - audience may be experiencing fatigue. Diversify content to avoid ad fatigue")
        elif avg_frequency < 1.5:
            recommendations.append(f"📢 Low frequency ({avg_frequency:.2f}x) - consider boosting content reach to increase visibility")
        
        if trend == "decreasing":
            recommendations.append("📉 Engagement is declining. Consider refreshing content strategy and posting times")
        else:
            recommendations.append("🚀 Engagement is increasing! Continue current strategy and scale up content production")
        
        # Website clicks analysis
        click_through_rate = (total_website_clicks / total_reach * 100) if total_reach > 0 else 0
        if click_through_rate < 1:
            recommendations.append(f"🔗 Low website click rate ({click_through_rate:.2f}%) - strengthen your CTAs and link placements")
        
        # Best posting times
        df['Hour'] = pd.to_datetime(df['Date']).dt.hour
        best_hour = df.groupby('Hour')['Engagement_Rate'].mean().idxmax()
        recommendations.append(f"⏰ Optimal posting time: Around {best_hour}:00 shows highest engagement")
        
    else:  # Digital Ads
        # Calculate key metrics
        avg_roas = df['ROAS'].mean()
        avg_aov = df['AOV'].mean()
        avg_cpa = df['CPA'].mean()
        avg_ctr = df['CTR'].mean()
        best_ad_type = df.groupby('Ad_Type')['ROAS'].mean().idxmax()
        best_ad_roas = df.groupby('Ad_Type')['ROAS'].mean().max()
        total_spend = df['Spend'].sum()
        total_revenue = df['Revenue'].sum()
        total_clicks = df['Clicks'].sum()
        total_outbound_clicks = df['Outbound_Clicks'].sum()
        total_lp_views = df['LP_Views'].sum()
        
        # Calculate conversion rates
        outbound_rate = (total_outbound_clicks / total_clicks * 100) if total_clicks > 0 else 0
        lp_view_rate = (total_lp_views / total_outbound_clicks * 100) if total_outbound_clicks > 0 else 0
        
        # Trend analysis
        df_sorted = df.sort_values('Date')
        recent_roas = df_sorted.tail(100)['ROAS'].mean()
        older_roas = df_sorted.head(100)['ROAS'].mean()
        trend = "increasing" if recent_roas > older_roas else "decreasing"
        trend_percent = abs(((recent_roas - older_roas) / older_roas) * 100)
        
        # Generate insights
        insights.append(f"💰 **Average ROAS**: RM {avg_roas:.2f} for every RM1 spent")
        insights.append(f"🛒 **Average Order Value**: RM {avg_aov:.2f} per transaction")
        insights.append(f"📈 **Trend**: ROAS {trend} by {trend_percent:.1f}% over the last 90 days")
        insights.append(f"🎯 **Best Performing Ad**: {best_ad_type} with ROAS {best_ad_roas:.2f}")
        insights.append(f"💵 **Total Spend**: RM {total_spend:,.2f} | **Total Revenue**: RM {total_revenue:,.2f}")
        insights.append(f"👆 **Click Funnel**: {total_clicks:,} clicks → {total_outbound_clicks:,} outbound ({outbound_rate:.1f}%) → {total_lp_views:,} LP views ({lp_view_rate:.1f}%)")
        
        # Generate recommendations
        if avg_roas < 2:
            recommendations.append("⚠️ Low ROAS (< 2). Consider optimizing targeting and ad creative")
        elif avg_roas >= 4:
            recommendations.append("🌟 Excellent ROAS! Consider scaling up budget on well-performing campaigns")
        
        recommendations.append(f"✅ Focus budget on '{best_ad_type}' - showing the best ROI")
        
        if avg_ctr < 2:
            recommendations.append("📉 Low CTR. Improve ad creative, copy, and targeting to get more clicks")
        
        if outbound_rate < 70:
            recommendations.append(f"🔗 Low outbound click rate ({outbound_rate:.1f}%) - ensure CTA is clear and compelling")
        
        if lp_view_rate < 80:
            recommendations.append(f"📄 Low LP view rate ({lp_view_rate:.1f}%) - optimize landing page load speed")
        
        if avg_aov < 100:
            recommendations.append(f"💡 Low AOV (RM {avg_aov:.2f}) - consider upselling and cross-selling strategies")
        
        if avg_cpa > 100:
            recommendations.append("💸 High CPA. Optimize conversion funnel and landing page to reduce cost per acquisition")
        
        recommendations.append("🔄 A/B test different ad variations to continuously improve performance")
    
    return insights, recommendations

def create_platform_comparison(category, platforms_data):
    """Create comparison charts across platforms"""
    
    comparison_data = []
    
    # Platform colors
    platform_colors = {
        'YouTube': '#FF0000',
        'Facebook': '#1877F2',
        'Instagram': '#E4405F',
        'TikTok': '#000000'
    }
    
    for platform, df in platforms_data.items():
        if category == "Branding":
            comparison_data.append({
                'Platform': platform,
                'Total Impressions': df['Impressions'].sum(),
                'Total Reach': df['Reach'].sum(),
                'Avg Frequency': df['Frequency'].mean(),
                'Total Followers': df['Followers'].max(),
                'Total Likes': df['Likes'].sum(),
                'Total Comments': df['Comments'].sum(),
                'Total Shares': df['Shares'].sum(),
                'Avg Engagement Rate': df['Engagement_Rate'].mean(),
                'Total Video Views': df['Views'].sum(),
                'Website Clicks': df['Website_Clicks'].sum(),
                'Total Engagement': df['Engagement'].sum(),
                'Color': platform_colors.get(platform, '#1f77b4')
            })
        else:
            comparison_data.append({
                'Platform': platform,
                'Total Clicks': df['Clicks'].sum(),
                'Total Outbound Clicks': df['Outbound_Clicks'].sum(),
                'Total LP Views': df['LP_Views'].sum(),
                'Avg CTR': df['CTR'].mean(),
                'Total Spend': df['Spend'].sum(),
                'Total Revenue': df['Revenue'].sum(),
                'Avg ROAS': df['ROAS'].mean(),
                'Avg AOV': df['AOV'].mean(),
                'Avg CPA': df['CPA'].mean(),
                'Color': platform_colors.get(platform, '#1f77b4')
            })
    
    return pd.DataFrame(comparison_data)

def display_metrics_cards(df, category):
    """Display key metrics in card format"""
    
    if category == "Branding":
        # First Row - 5 metrics
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            total_impressions = df['Impressions'].sum()
            st.metric("👁️ Total Impressions", f"{total_impressions:,.0f}")
        
        with col2:
            total_reach = df['Reach'].sum()
            st.metric("📢 Total Reach", f"{total_reach:,.0f}")
        
        with col3:
            avg_frequency = df['Frequency'].mean()
            st.metric("🔄 Frequency", f"{avg_frequency:.2f}")
        
        with col4:
            # Get max followers (represents current follower count)
            total_followers = df['Followers'].max()
            st.metric("👥 Total Followers", f"{total_followers:,.0f}")
        
        with col5:
            total_likes = df['Likes'].sum()
            st.metric("❤️ Total Likes", f"{total_likes:,.0f}")
        
        # Second Row - 5 metrics
        col6, col7, col8, col9, col10 = st.columns(5)
        
        with col6:
            total_comments = df['Comments'].sum()
            st.metric("💬 Total Comments", f"{total_comments:,.0f}")
        
        with col7:
            total_shares = df['Shares'].sum()
            st.metric("🔁 Total Share", f"{total_shares:,.0f}")
        
        with col8:
            avg_engagement_rate = df['Engagement_Rate'].mean()
            st.metric("📊 Avg Engagement Rate", f"{avg_engagement_rate:.2f}%")
        
        with col9:
            total_video_views = df['Views'].sum()
            st.metric("📹 Total Video Views", f"{total_video_views:,.0f}")
        
        with col10:
            total_website_clicks = df['Website_Clicks'].sum()
            st.metric("🔗 Website Clicks", f"{total_website_clicks:,.0f}")
    
    else:  # Digital Ads
        # First Row - 4 metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            total_spend = df['Spend'].sum()
            st.metric("💰 Total Spend", f"RM {total_spend:,.2f}")
        
        with col2:
            total_clicks = df['Clicks'].sum()
            st.metric("👆 Total Clicks", f"{total_clicks:,.0f}")
        
        with col3:
            avg_ctr = df['CTR'].mean()
            st.metric("📊 CTR", f"{avg_ctr:.2f}%")
        
        with col4:
            total_outbound_clicks = df['Outbound_Clicks'].sum()
            st.metric("🔗 Outbound Clicks", f"{total_outbound_clicks:,.0f}")
        
        # Second Row - 4 metrics
        col5, col6, col7, col8 = st.columns(4)
        
        with col5:
            total_lp_views = df['LP_Views'].sum()
            st.metric("📄 LP Views", f"{total_lp_views:,.0f}")
        
        with col6:
            total_revenue = df['Revenue'].sum()
            st.metric("💵 Total Revenue", f"RM {total_revenue:,.2f}")
        
        with col7:
            avg_roas = df['ROAS'].mean()
            st.metric("📈 ROAS", f"{avg_roas:.2f}x")
        
        with col8:
            avg_aov = df['AOV'].mean()
            st.metric("🛒 AOV", f"RM {avg_aov:.2f}")

def create_trend_chart(df, category):
    """Create trend line chart"""
    
    # Platform colors
    platform_colors = {
        'YouTube': '#FF0000',
        'Facebook': '#1877F2',
        'Instagram': '#E4405F',
        'TikTok': '#000000'
    }
    
    platform = df['Platform'].iloc[0]
    color = platform_colors.get(platform, '#667eea')
    
    df_daily = df.groupby(df['Date'].dt.date).agg({
        'Engagement_Rate' if category == "Branding" else 'ROAS': 'mean',
        'Reach' if category == "Branding" else 'Spend': 'sum'
    }).reset_index()
    
    if category == "Branding":
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df_daily['Date'],
            y=df_daily['Engagement_Rate'],
            mode='lines+markers',
            name='Engagement Rate',
            line=dict(color=color, width=3),
            marker=dict(size=6, color=color)
        ))
        fig.update_layout(
            title=f'{platform} - Engagement Rate Trend (90 Days)',
            xaxis_title='Date',
            yaxis_title='Engagement Rate (%)',
            hovermode='x unified',
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Inter, sans-serif', size=12)
        )
    else:
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df_daily['Date'],
            y=df_daily['ROAS'],
            mode='lines+markers',
            name='ROAS',
            line=dict(color=color, width=3),
            marker=dict(size=6, color=color)
        ))
        fig.update_layout(
            title=f'{platform} - ROAS Trend (90 Days)',
            xaxis_title='Date',
            yaxis_title='ROAS',
            hovermode='x unified',
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Inter, sans-serif', size=12)
        )
    
    return fig

def create_content_performance_chart(df, category):
    """Create bar chart for content/ad type performance"""
    
    if category == "Branding":
        perf_data = df.groupby('Content_Type').agg({
            'Engagement_Rate': 'mean',
            'Reach': 'mean',
            'Views': 'mean'
        }).reset_index()
        
        fig = px.bar(
            perf_data,
            x='Content_Type',
            y='Engagement_Rate',
            title='Performance by Content Type',
            labels={'Engagement_Rate': 'Avg Engagement Rate (%)', 'Content_Type': 'Content Type'},
            color='Engagement_Rate',
            color_continuous_scale=['#667eea', '#764ba2', '#f093fb']
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Inter, sans-serif', size=12)
        )
    else:
        perf_data = df.groupby('Ad_Type').agg({
            'ROAS': 'mean',
            'CTR': 'mean',
            'CPA': 'mean'
        }).reset_index()
        
        fig = px.bar(
            perf_data,
            x='Ad_Type',
            y='ROAS',
            title='Performance by Ad Type',
            labels={'ROAS': 'Avg ROAS', 'Ad_Type': 'Ad Type'},
            color='ROAS',
            color_continuous_scale=['#4facfe', '#00f2fe', '#43e97b']
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Inter, sans-serif', size=12)
        )
    
    return fig

def display_top_content(df, category):
    """Display top performing content table"""
    
    st.subheader("🏆 Top Performing Content")
    
    if category == "Branding":
        top_content = df.nlargest(10, 'Engagement_Rate')[
            ['Date', 'Content_Type', 'Engagement_Rate', 'Reach', 'Engagement', 'Views']
        ].copy()
        top_content['Date'] = pd.to_datetime(top_content['Date']).dt.strftime('%Y-%m-%d')
        st.dataframe(top_content, use_container_width=True)
    else:
        top_ads = df.nlargest(10, 'ROAS')[
            ['Date', 'Ad_Type', 'ROAS', 'Spend', 'Revenue', 'CTR', 'CPA']
        ].copy()
        top_ads['Date'] = pd.to_datetime(top_ads['Date']).dt.strftime('%Y-%m-%d')
        top_ads['Spend'] = top_ads['Spend'].apply(lambda x: f"RM {x:,.2f}")
        top_ads['Revenue'] = top_ads['Revenue'].apply(lambda x: f"RM {x:,.2f}")
        st.dataframe(top_ads, use_container_width=True)

def display_demographic_analysis(platform):
    """Display demographic analysis charts"""
    
    st.subheader("👥 Audience Demographics")
    
    demo_data = generate_demographic_data(platform)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Age distribution
        fig_age = px.pie(
            demo_data['age'],
            values='Percentage',
            names='Age_Group',
            title='Age Distribution',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_age.update_layout(
            font=dict(family='Inter, sans-serif', size=12)
        )
        st.plotly_chart(fig_age, use_container_width=True)
        
        # Income level
        fig_income = px.bar(
            demo_data['income'],
            x='Income_Level',
            y='Percentage',
            title='Income Level Distribution',
            color='Percentage',
            color_continuous_scale=['#667eea', '#764ba2']
        )
        fig_income.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Inter, sans-serif', size=12),
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig_income, use_container_width=True)
    
    with col2:
        # Gender distribution
        fig_gender = px.pie(
            demo_data['gender'],
            values='Percentage',
            names='Gender',
            title='Gender Distribution',
            color_discrete_sequence=['#667eea', '#f093fb', '#4facfe']
        )
        fig_gender.update_layout(
            font=dict(family='Inter, sans-serif', size=12)
        )
        st.plotly_chart(fig_gender, use_container_width=True)
        
        # Device usage
        fig_device = px.bar(
            demo_data['device'],
            x='Device',
            y='Percentage',
            title='Device Usage',
            color='Percentage',
            color_continuous_scale=['#4facfe', '#00f2fe']
        )
        fig_device.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Inter, sans-serif', size=12)
        )
        st.plotly_chart(fig_device, use_container_width=True)
    
    # Demographic insights
    st.markdown('<div class="insight-box">', unsafe_allow_html=True)
    st.markdown("**📊 Demographic Insights:**")
    
    # Get top age group
    top_age = demo_data['age'].loc[demo_data['age']['Percentage'].idxmax()]
    st.markdown(f"• **Dominant Age Group**: {top_age['Age_Group']} ({top_age['Percentage']:.1f}% of audience)")
    
    # Get gender breakdown
    top_gender = demo_data['gender'].loc[demo_data['gender']['Percentage'].idxmax()]
    st.markdown(f"• **Primary Gender**: {top_gender['Gender']} ({top_gender['Percentage']:.1f}%)")
    
    # Get device preference
    top_device = demo_data['device'].loc[demo_data['device']['Percentage'].idxmax()]
    st.markdown(f"• **Preferred Device**: {top_device['Device']} ({top_device['Percentage']:.1f}%)")
    
    # Income insight
    top_income = demo_data['income'].loc[demo_data['income']['Percentage'].idxmax()]
    st.markdown(f"• **Top Income Bracket**: {top_income['Income_Level']} ({top_income['Percentage']:.1f}%)")
    
    st.markdown('</div>', unsafe_allow_html=True)

def display_geographic_analysis(platform):
    """Display geographic analysis charts"""
    
    st.subheader("🌍 Geographic Distribution")
    
    geo_data = generate_geographic_data(platform)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Top 10 states
        fig_states = px.bar(
            geo_data['states'].head(10),
            x='State',
            y='Percentage',
            title='Top 10 States by Audience',
            color='Percentage',
            color_continuous_scale=['#43e97b', '#38f9d7']
        )
        fig_states.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Inter, sans-serif', size=12),
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig_states, use_container_width=True)
        
        # Urban vs Rural
        fig_urban = px.pie(
            geo_data['urban_rural'],
            values='Percentage',
            names='Area_Type',
            title='Urban vs Suburban vs Rural',
            color_discrete_sequence=['#667eea', '#764ba2', '#f093fb']
        )
        fig_urban.update_layout(
            font=dict(family='Inter, sans-serif', size=12)
        )
        st.plotly_chart(fig_urban, use_container_width=True)
    
    with col2:
        # Top cities
        fig_cities = px.bar(
            geo_data['cities'],
            x='City',
            y='Percentage',
            title='Top 10 Cities by Audience',
            color='Percentage',
            color_continuous_scale=['#fa709a', '#fee140']
        )
        fig_cities.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Inter, sans-serif', size=12),
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig_cities, use_container_width=True)
        
        # State distribution table
        st.markdown("**📍 Full State Breakdown:**")
        display_geo_table = geo_data['states'][['State', 'Percentage', 'Users']].head(10)
        st.dataframe(display_geo_table, use_container_width=True, hide_index=True)
    
    # Geographic insights
    st.markdown('<div class="insight-box">', unsafe_allow_html=True)
    st.markdown("**🌍 Geographic Insights:**")
    
    # Top state
    top_state = geo_data['states'].iloc[0]
    st.markdown(f"• **Top State**: {top_state['State']} with {top_state['Percentage']:.1f}% of total audience ({top_state['Users']:,} users)")
    
    # Top city
    top_city = geo_data['cities'].iloc[0]
    st.markdown(f"• **Top City**: {top_city['City']} with {top_city['Percentage']:.1f}% concentration")
    
    # Urban vs Rural insight
    urban_pct = geo_data['urban_rural'].loc[geo_data['urban_rural']['Area_Type'] == 'Urban', 'Percentage'].values[0]
    st.markdown(f"• **Urban Dominance**: {urban_pct:.1f}% of audience from urban areas")
    
    # Top 3 states
    top_3_states = geo_data['states'].head(3)
    top_3_total = top_3_states['Percentage'].sum()
    st.markdown(f"• **Concentration**: Top 3 states account for {top_3_total:.1f}% of total audience")
    
    st.markdown('</div>', unsafe_allow_html=True)

# Display overview for all platforms
def display_all_platforms_overview(main_menu):
    """Display overview with all platforms metrics and comparison"""
    
    st.header(f"📊 {main_menu} - All Platforms Overview")
    
    # Generate data for all platforms
    platforms_data = {}
    all_data = []
    for plat in ["YouTube", "Facebook", "Instagram", "TikTok"]:
        df = generate_mock_data(main_menu, plat, 1000)
        platforms_data[plat] = df
        all_data.append(df)
    
    # Combine all data
    combined_df = pd.concat(all_data, ignore_index=True)
    
    # Display overall metrics cards
    st.subheader("🎯 Overall Performance Metrics")
    display_metrics_cards(combined_df, main_menu)
    
    st.markdown("---")
    
    # Platform Comparison Section
    st.subheader("🔄 Platform Comparison")
    
    # Create comparison dataframe
    comparison_df = create_platform_comparison(main_menu, platforms_data)
    
    # Display comparison table
    st.dataframe(comparison_df, use_container_width=True)
    
    # Create comparison charts
    col1, col2 = st.columns(2)
    
    with col1:
        if main_menu == "Branding":
            fig = px.bar(
                comparison_df,
                x='Platform',
                y='Avg Engagement Rate',
                title='Engagement Rate Comparison',
                color='Platform',
                color_discrete_map={'Facebook': '#1877F2', 'Instagram': '#E4405F', 
                                   'TikTok': '#000000', 'YouTube': '#FF0000'},
                text='Avg Engagement Rate'
            )
            fig.update_traces(texttemplate='%{text:.2f}%', textposition='outside')
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter, sans-serif', size=12),
                showlegend=False
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            fig = px.bar(
                comparison_df,
                x='Platform',
                y='Avg ROAS',
                title='ROAS Comparison',
                color='Platform',
                color_discrete_map={'Facebook': '#1877F2', 'Instagram': '#E4405F', 
                                   'TikTok': '#000000', 'YouTube': '#FF0000'},
                text='Avg ROAS'
            )
            fig.update_traces(texttemplate='%{text:.2f}x', textposition='outside')
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter, sans-serif', size=12),
                showlegend=False
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if main_menu == "Branding":
            fig2 = px.bar(
                comparison_df,
                x='Platform',
                y='Total Reach',
                title='Total Reach Comparison',
                color='Platform',
                color_discrete_map={'Facebook': '#1877F2', 'Instagram': '#E4405F', 
                                   'TikTok': '#000000', 'YouTube': '#FF0000'}
            )
            fig2.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter, sans-serif', size=12),
                showlegend=False
            )
            st.plotly_chart(fig2, use_container_width=True)
        else:
            fig2 = px.bar(
                comparison_df,
                x='Platform',
                y='Avg CTR',
                title='CTR Comparison',
                color='Platform',
                color_discrete_map={'Facebook': '#1877F2', 'Instagram': '#E4405F', 
                                   'TikTok': '#000000', 'YouTube': '#FF0000'},
                text='Avg CTR'
            )
            fig2.update_traces(texttemplate='%{text:.2f}%', textposition='outside')
            fig2.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter, sans-serif', size=12),
                showlegend=False
            )
            st.plotly_chart(fig2, use_container_width=True)
    
    st.markdown("---")
    
    # Additional metrics for Branding
    if main_menu == "Branding":
        st.subheader("📊 Engagement & Growth Metrics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Social Engagement Breakdown
            fig_engagement = px.bar(
                comparison_df,
                x='Platform',
                y=['Total Likes', 'Total Comments', 'Total Shares'],
                title='Social Engagement Breakdown by Platform',
                color_discrete_sequence=['#e91e63', '#9c27b0', '#3f51b5'],
                barmode='group'
            )
            fig_engagement.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter, sans-serif', size=12),
                legend_title_text='Metric'
            )
            st.plotly_chart(fig_engagement, use_container_width=True)
        
        with col2:
            # Frequency Comparison
            fig_freq = px.bar(
                comparison_df,
                x='Platform',
                y='Avg Frequency',
                title='Average Frequency Comparison',
                color='Platform',
                color_discrete_map={'Facebook': '#1877F2', 'Instagram': '#E4405F', 
                                   'TikTok': '#000000', 'YouTube': '#FF0000'},
                text='Avg Frequency'
            )
            fig_freq.update_traces(texttemplate='%{text:.2f}x', textposition='outside')
            fig_freq.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter, sans-serif', size=12),
                showlegend=False
            )
            st.plotly_chart(fig_freq, use_container_width=True)
        
        st.markdown("---")
    
    # Additional metrics for Digital Ads
    if main_menu == "Digital Ads":
        st.subheader("📊 Click Funnel & Revenue Metrics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Click Funnel Chart
            fig_funnel = px.bar(
                comparison_df,
                x='Platform',
                y=['Total Clicks', 'Total Outbound Clicks', 'Total LP Views'],
                title='Click Funnel by Platform',
                color_discrete_sequence=['#667eea', '#764ba2', '#f093fb'],
                barmode='group'
            )
            fig_funnel.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter, sans-serif', size=12),
                legend_title_text='Metric'
            )
            st.plotly_chart(fig_funnel, use_container_width=True)
        
        with col2:
            # AOV Comparison
            fig_aov = px.bar(
                comparison_df,
                x='Platform',
                y='Avg AOV',
                title='Average Order Value (AOV) Comparison',
                color='Platform',
                color_discrete_map={'Facebook': '#1877F2', 'Instagram': '#E4405F', 
                                   'TikTok': '#000000', 'YouTube': '#FF0000'},
                text='Avg AOV'
            )
            fig_aov.update_traces(texttemplate='RM %{text:.2f}', textposition='outside')
            fig_aov.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter, sans-serif', size=12),
                showlegend=False
            )
            st.plotly_chart(fig_aov, use_container_width=True)
        
        st.markdown("---")
    
    # Combined trends
    st.subheader("📈 Performance Trends")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Trend chart for all platforms
        if main_menu == "Branding":
            trend_data = []
            for plat, df in platforms_data.items():
                df_daily = df.groupby(df['Date'].dt.date)['Engagement_Rate'].mean().reset_index()
                df_daily['Platform'] = plat
                trend_data.append(df_daily)
            
            trend_combined = pd.concat(trend_data, ignore_index=True)
            fig = px.line(
                trend_combined,
                x='Date',
                y='Engagement_Rate',
                color='Platform',
                color_discrete_map={'Facebook': '#1877F2', 'Instagram': '#E4405F', 
                                   'TikTok': '#000000', 'YouTube': '#FF0000'},
                title='Engagement Rate Trend - All Platforms',
                markers=True
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter, sans-serif', size=12)
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            trend_data = []
            for plat, df in platforms_data.items():
                df_daily = df.groupby(df['Date'].dt.date)['ROAS'].mean().reset_index()
                df_daily['Platform'] = plat
                trend_data.append(df_daily)
            
            trend_combined = pd.concat(trend_data, ignore_index=True)
            fig = px.line(
                trend_combined,
                x='Date',
                y='ROAS',
                color='Platform',
                color_discrete_map={'Facebook': '#1877F2', 'Instagram': '#E4405F', 
                                   'TikTok': '#000000', 'YouTube': '#FF0000'},
                title='ROAS Trend - All Platforms',
                markers=True
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter, sans-serif', size=12)
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Content/Ad type performance across all platforms
        content_chart = create_content_performance_chart(combined_df, main_menu)
        st.plotly_chart(content_chart, use_container_width=True)
    
    st.markdown("---")
    
    # Aggregate Audience Analysis (MOVED UP - BEFORE AI INSIGHTS)
    st.header("👥 Aggregate Audience Analysis (All Platforms)")
    
    st.subheader("📊 Combined Demographics")
    
    # Aggregate demographic data from all platforms
    all_demo_data = []
    for plat in platforms_data.keys():
        demo = generate_demographic_data(plat)
        all_demo_data.append(demo)
    
    # Average age distribution across platforms
    age_combined = pd.concat([d['age'] for d in all_demo_data])
    age_avg = age_combined.groupby('Age_Group')['Percentage'].mean().reset_index()
    
    gender_combined = pd.concat([d['gender'] for d in all_demo_data])
    gender_avg = gender_combined.groupby('Gender')['Percentage'].mean().reset_index()
    
    device_combined = pd.concat([d['device'] for d in all_demo_data])
    device_avg = device_combined.groupby('Device')['Percentage'].mean().reset_index()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        fig_age_all = px.pie(
            age_avg,
            values='Percentage',
            names='Age_Group',
            title='Average Age Distribution (All Platforms)',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_age_all.update_layout(font=dict(family='Inter, sans-serif', size=11))
        st.plotly_chart(fig_age_all, use_container_width=True)
    
    with col2:
        fig_gender_all = px.pie(
            gender_avg,
            values='Percentage',
            names='Gender',
            title='Average Gender Distribution (All Platforms)',
            color_discrete_sequence=['#667eea', '#f093fb', '#4facfe']
        )
        fig_gender_all.update_layout(font=dict(family='Inter, sans-serif', size=11))
        st.plotly_chart(fig_gender_all, use_container_width=True)
    
    with col3:
        fig_device_all = px.pie(
            device_avg,
            values='Percentage',
            names='Device',
            title='Average Device Usage (All Platforms)',
            color_discrete_sequence=['#4facfe', '#00f2fe', '#43e97b']
        )
        fig_device_all.update_layout(font=dict(family='Inter, sans-serif', size=11))
        st.plotly_chart(fig_device_all, use_container_width=True)
    
    st.markdown("---")
    
    st.subheader("🌍 Combined Geographic Distribution")
    
    # Aggregate geographic data
    all_geo_data = []
    for plat in platforms_data.keys():
        geo = generate_geographic_data(plat)
        all_geo_data.append(geo)
    
    # Average state distribution
    states_combined = pd.concat([g['states'] for g in all_geo_data])
    states_avg = states_combined.groupby('State').agg({
        'Percentage': 'mean',
        'Users': 'sum'
    }).reset_index().sort_values('Percentage', ascending=False)
    
    urban_combined = pd.concat([g['urban_rural'] for g in all_geo_data])
    urban_avg = urban_combined.groupby('Area_Type')['Percentage'].mean().reset_index()
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_states_all = px.bar(
            states_avg.head(10),
            x='State',
            y='Percentage',
            title='Top 10 States (All Platforms Average)',
            color='Percentage',
            color_continuous_scale=['#43e97b', '#38f9d7']
        )
        fig_states_all.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Inter, sans-serif', size=11),
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig_states_all, use_container_width=True)
    
    with col2:
        fig_urban_all = px.pie(
            urban_avg,
            values='Percentage',
            names='Area_Type',
            title='Urban vs Suburban vs Rural (All Platforms)',
            color_discrete_sequence=['#667eea', '#764ba2', '#f093fb']
        )
        fig_urban_all.update_layout(font=dict(family='Inter, sans-serif', size=11))
        st.plotly_chart(fig_urban_all, use_container_width=True)
    
    # Aggregate insights
    st.markdown('<div class="insight-box">', unsafe_allow_html=True)
    st.markdown("**📊 Aggregate Audience Insights:**")
    
    top_age_all = age_avg.loc[age_avg['Percentage'].idxmax()]
    st.markdown(f"• **Dominant Age Group (All Platforms)**: {top_age_all['Age_Group']} ({top_age_all['Percentage']:.1f}% average)")
    
    top_gender_all = gender_avg.loc[gender_avg['Percentage'].idxmax()]
    st.markdown(f"• **Primary Gender (All Platforms)**: {top_gender_all['Gender']} ({top_gender_all['Percentage']:.1f}% average)")
    
    top_device_all = device_avg.loc[device_avg['Percentage'].idxmax()]
    st.markdown(f"• **Preferred Device (All Platforms)**: {top_device_all['Device']} ({top_device_all['Percentage']:.1f}% average)")
    
    top_state_all = states_avg.iloc[0]
    st.markdown(f"• **Top State (All Platforms)**: {top_state_all['State']} with {top_state_all['Percentage']:.1f}% average")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # AI Comparison Insights (NOW BELOW AUDIENCE ANALYSIS)
    st.subheader("🤖 AI-Powered Cross-Platform Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.subheader("📊 Key Insights")
        
        if main_menu == "Branding":
            best_platform = comparison_df.loc[comparison_df['Avg Engagement Rate'].idxmax(), 'Platform']
            best_engagement = comparison_df['Avg Engagement Rate'].max()
            worst_platform = comparison_df.loc[comparison_df['Avg Engagement Rate'].idxmin(), 'Platform']
            worst_engagement = comparison_df['Avg Engagement Rate'].min()
            
            st.markdown(f"🏆 **Best Platform**: {best_platform} with {best_engagement:.2f}% engagement rate")
            st.markdown(f"📉 **Needs Attention**: {worst_platform} with {worst_engagement:.2f}% engagement rate")
            st.markdown(f"📊 **Performance Gap**: {best_engagement - worst_engagement:.2f}% difference between top and bottom platform")
            
            total_reach = comparison_df['Total Reach'].sum()
            st.markdown(f"👥 **Total Reach**: {total_reach:,.0f} across all platforms")
        else:
            best_platform = comparison_df.loc[comparison_df['Avg ROAS'].idxmax(), 'Platform']
            best_roas = comparison_df['Avg ROAS'].max()
            worst_platform = comparison_df.loc[comparison_df['Avg ROAS'].idxmin(), 'Platform']
            worst_roas = comparison_df['Avg ROAS'].min()
            
            st.markdown(f"🏆 **Best Platform**: {best_platform} with ROAS {best_roas:.2f}x")
            st.markdown(f"📉 **Needs Attention**: {worst_platform} with ROAS {worst_roas:.2f}x")
            
            total_spend = comparison_df['Total Spend'].sum()
            total_revenue = comparison_df['Total Revenue'].sum()
            overall_roas = total_revenue / total_spend if total_spend > 0 else 0
            st.markdown(f"💰 **Overall ROAS**: {overall_roas:.2f}x (RM {total_revenue:,.2f} revenue from RM {total_spend:,.2f} spend)")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
        st.subheader("💡 Recommendations")
        
        if main_menu == "Branding":
            st.markdown(f"✅ **Scale Up**: Increase content production for {best_platform} as it's showing best engagement")
            st.markdown(f"🔧 **Optimize**: Review and improve strategy for {worst_platform}")
            st.markdown(f"📋 **Cross-Learn**: Apply successful tactics from {best_platform} to other platforms")
            st.markdown("🎯 **Focus**: Prioritize platforms with highest engagement for maximum impact")
            st.markdown("📊 **Monitor**: Track performance weekly and adjust strategy accordingly")
        else:
            st.markdown(f"💸 **Budget Allocation**: Shift more budget to {best_platform} to maximize ROI")
            st.markdown(f"🔧 **Campaign Review**: Analyze and optimize campaigns on {worst_platform}")
            st.markdown(f"🎯 **Best Practices**: Replicate winning strategies from {best_platform}")
            st.markdown("💰 **Cost Efficiency**: Focus on platforms with best CPA and ROAS")
            st.markdown("🔄 **A/B Testing**: Continuously test and optimize ads across all platforms")
        
        st.markdown('</div>', unsafe_allow_html=True)

# Display single platform view
def display_single_platform(main_menu, platform):
    """Display metrics for a single platform"""
    
    st.header(f"{main_menu} - {platform}")
    
    # Generate data for selected platform
    df = generate_mock_data(main_menu, platform, 1000)
    
    # Display metrics cards
    display_metrics_cards(df, main_menu)
    
    st.markdown("---")
    
    # Create two columns for charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Trend chart
        trend_chart = create_trend_chart(df, main_menu)
        st.plotly_chart(trend_chart, use_container_width=True)
    
    with col2:
        # Content performance chart
        content_chart = create_content_performance_chart(df, main_menu)
        st.plotly_chart(content_chart, use_container_width=True)
    
    st.markdown("---")
    
    # Top performing content
    display_top_content(df, main_menu)
    
    st.markdown("---")
    
    # Audience Analysis Section (MOVED UP - BEFORE AI INSIGHTS)
    st.header("👥 Audience Analysis")
    
    # Demographic Analysis
    display_demographic_analysis(platform)
    
    st.markdown("---")
    
    # Geographic Analysis
    display_geographic_analysis(platform)
    
    st.markdown("---")
    
    # AI Insights Section (NOW BELOW AUDIENCE ANALYSIS)
    st.header("🤖 AI-Powered Insights & Recommendations")
    
    insights, recommendations = generate_ai_insights(df, main_menu, platform)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.subheader("📊 Key Insights")
        for insight in insights:
            st.markdown(insight)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
        st.subheader("💡 Recommendations")
        for rec in recommendations:
            st.markdown(rec)
        st.markdown('</div>', unsafe_allow_html=True)

# Display Keyword Research
def display_keyword_research():
    """Display keyword research tool similar to Google Keyword Planner"""
    
    st.header("🔍 Keyword Research Tool")
    st.markdown("Analyze keyword search volume, competition, and bidding data - Enter up to 5 keywords")
    
    # Keyword Input Section
    col1, col2 = st.columns([3, 1])
    
    with col1:
        keyword_input = st.text_area(
            "Enter keywords (one per line or comma-separated, max 5)",
            placeholder="Add up to 5 keywords",
            help="Enter up to 5 keywords. Separate by new line or comma.",
            height=150
        )
    
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        search_button = st.button("🔍 Search", type="primary", use_container_width=True)
    
    # Only proceed if user has entered keywords and clicked search
    if keyword_input and search_button:
        
        # Parse keywords - split by newline or comma
        keywords_raw = keyword_input.replace(',', '\n').split('\n')
        keywords = [k.strip() for k in keywords_raw if k.strip()]
        
        # Validate max 5 keywords
        if len(keywords) > 5:
            st.error("⚠️ Maximum 5 keywords allowed. Please remove some keywords and try again.")
            return
        
        if len(keywords) == 0:
            st.warning("⚠️ Please enter at least one keyword.")
            return
        
        st.success(f"✅ Analyzing {len(keywords)} keyword(s)...")
        
        st.markdown("---")
        
        # Generate data for all keywords
        all_keywords_data = []
        for keyword in keywords:
            data = generate_keyword_data(keyword)
            all_keywords_data.append(data)
        
        # Create comparison table
        st.subheader("📊 Keywords Comparison Overview")
        
        comparison_df = pd.DataFrame([
            {
                'Keyword': data['keyword'],
                'Avg Monthly Searches': data['avg_monthly_searches'],
                'Competition': data['competition'],
                'Bid Low (RM)': data['bid_low'],
                'Bid High (RM)': data['bid_high'],
                'Avg Bid (RM)': round((data['bid_low'] + data['bid_high']) / 2, 2)
            }
            for data in all_keywords_data
        ])
        
        # Style the comparison table
        st.dataframe(
            comparison_df,
            use_container_width=True,
            hide_index=True
        )
        
        # Download button for comparison data
        csv = comparison_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Keywords Comparison (CSV)",
            data=csv,
            file_name="keywords_comparison.csv",
            mime="text/csv",
            use_container_width=False
        )
        
        st.markdown("---")
        
        # Comparison Charts
        st.subheader("📈 Visual Comparison")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Search Volume Comparison
            fig_volume = px.bar(
                comparison_df,
                x='Keyword',
                y='Avg Monthly Searches',
                title='Search Volume Comparison',
                color='Avg Monthly Searches',
                color_continuous_scale=['#667eea', '#764ba2', '#f093fb'],
                text='Avg Monthly Searches'
            )
            fig_volume.update_traces(texttemplate='%{text:,}', textposition='outside')
            fig_volume.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family="Inter, sans-serif", size=12),
                xaxis_tickangle=-45
            )
            st.plotly_chart(fig_volume, use_container_width=True)
        
        with col2:
            # Average Bid Comparison
            fig_bid = px.bar(
                comparison_df,
                x='Keyword',
                y='Avg Bid (RM)',
                title='Average Bid Price Comparison',
                color='Competition',
                color_discrete_map={
                    'Low': '#4caf50',
                    'Medium': '#ff9800',
                    'High': '#f44336'
                },
                text='Avg Bid (RM)'
            )
            fig_bid.update_traces(texttemplate='RM %{text:.2f}', textposition='outside')
            fig_bid.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family="Inter, sans-serif", size=12),
                xaxis_tickangle=-45
            )
            st.plotly_chart(fig_bid, use_container_width=True)
        
        st.markdown("---")
        
        # Competition Distribution
        st.subheader("🎯 Competition Analysis")
        
        competition_counts = comparison_df['Competition'].value_counts().reset_index()
        competition_counts.columns = ['Competition', 'Count']
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            fig_competition = px.pie(
                competition_counts,
                values='Count',
                names='Competition',
                title='Competition Level Distribution',
                color='Competition',
                color_discrete_map={
                    'Low': '#4caf50',
                    'Medium': '#ff9800',
                    'High': '#f44336'
                }
            )
            fig_competition.update_layout(
                font=dict(family="Inter, sans-serif", size=12)
            )
            st.plotly_chart(fig_competition, use_container_width=True)
        
        with col2:
            st.markdown("**📊 Summary:**")
            st.metric("Total Keywords", len(keywords))
            st.metric("Highest Volume", f"{comparison_df['Avg Monthly Searches'].max():,}")
            st.metric("Lowest Volume", f"{comparison_df['Avg Monthly Searches'].min():,}")
            avg_all_searches = comparison_df['Avg Monthly Searches'].mean()
            st.metric("Average Volume", f"{avg_all_searches:,.0f}")
        
        st.markdown("---")
        
        # Individual Keyword Details
        st.subheader("🔍 Individual Keyword Analysis")
        
        # Create tabs for each keyword
        tabs = st.tabs([f"📌 {kw}" for kw in keywords])
        
        for idx, (tab, keyword) in enumerate(zip(tabs, keywords)):
            with tab:
                keyword_data = all_keywords_data[idx]
                
                # Metrics Cards for individual keyword
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric(
                        "Avg Monthly Searches",
                        f"{keyword_data['avg_monthly_searches']:,}"
                    )
                
                with col2:
                    competition_color = {
                        'Low': '🟢',
                        'Medium': '🟡',
                        'High': '🔴'
                    }
                    st.metric(
                        "Competition",
                        f"{competition_color[keyword_data['competition']]} {keyword_data['competition']}"
                    )
                
                with col3:
                    st.metric(
                        "Bid Low",
                        f"RM {keyword_data['bid_low']:.2f}"
                    )
                
                with col4:
                    st.metric(
                        "Bid High",
                        f"RM {keyword_data['bid_high']:.2f}"
                    )
                
                # Search Trend Chart for this keyword
                st.markdown("**📈 Search Volume Trend (Last 12 Months)**")
                trend_df = generate_keyword_trends(keyword)
                
                fig_trend = px.line(
                    trend_df,
                    x='Month',
                    y='Search Volume',
                    markers=True,
                    title=f'Trend for "{keyword}"'
                )
                
                fig_trend.update_traces(
                    line_color='#667eea',
                    line_width=3,
                    marker=dict(size=8, color='#764ba2')
                )
                
                fig_trend.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(family="Inter, sans-serif", size=11),
                    hovermode='x unified',
                    height=300
                )
                
                st.plotly_chart(fig_trend, use_container_width=True)
                
                # Related Keywords & Topics in columns
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**🔗 Related Keywords**")
                    related_df = generate_related_keywords(keyword, 10)
                    st.dataframe(
                        related_df,
                        use_container_width=True,
                        height=300,
                        hide_index=True
                    )
                
                with col2:
                    st.markdown("**📚 Topic Clusters**")
                    topics_df = generate_topic_clusters(keyword)
                    st.dataframe(
                        topics_df,
                        use_container_width=True,
                        height=300,
                        hide_index=True
                    )
                
                # Insights for this keyword
                st.markdown('<div class="insight-box">', unsafe_allow_html=True)
                st.markdown("**💡 Quick Insights**")
                
                if keyword_data['avg_monthly_searches'] > 50000:
                    st.markdown(f"🔥 High demand keyword ({keyword_data['avg_monthly_searches']:,} searches/month)")
                elif keyword_data['avg_monthly_searches'] > 10000:
                    st.markdown(f"📊 Moderate demand ({keyword_data['avg_monthly_searches']:,} searches/month)")
                else:
                    st.markdown(f"💡 Niche keyword ({keyword_data['avg_monthly_searches']:,} searches/month)")
                
                avg_bid = (keyword_data['bid_low'] + keyword_data['bid_high']) / 2
                st.markdown(f"💰 Average CPC: RM {avg_bid:.2f} | Competition: {keyword_data['competition']}")
                
                st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Overall Recommendations
        st.subheader("🤖 AI-Powered Recommendations")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="insight-box">', unsafe_allow_html=True)
            st.markdown("**📊 Key Insights**")
            
            # Best opportunity keyword
            low_comp_high_vol = comparison_df[comparison_df['Competition'] == 'Low'].sort_values('Avg Monthly Searches', ascending=False)
            if not low_comp_high_vol.empty:
                best_kw = low_comp_high_vol.iloc[0]
                st.markdown(f"✨ **Best Opportunity**: '{best_kw['Keyword']}' - Low competition with {best_kw['Avg Monthly Searches']:,} searches")
            
            # Highest volume
            top_vol = comparison_df.loc[comparison_df['Avg Monthly Searches'].idxmax()]
            st.markdown(f"🔥 **Highest Volume**: '{top_vol['Keyword']}' with {top_vol['Avg Monthly Searches']:,} monthly searches")
            
            # Most expensive
            top_cost = comparison_df.loc[comparison_df['Avg Bid (RM)'].idxmax()]
            st.markdown(f"💰 **Most Expensive**: '{top_cost['Keyword']}' - RM {top_cost['Avg Bid (RM)']:.2f} avg CPC")
            
            # Total potential reach
            total_searches = comparison_df['Avg Monthly Searches'].sum()
            st.markdown(f"📊 **Total Monthly Volume**: {total_searches:,} across all keywords")
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
            st.markdown("**💡 Strategic Recommendations**")
            
            # High competition warnings
            high_comp = comparison_df[comparison_df['Competition'] == 'High']
            if not high_comp.empty:
                st.markdown(f"⚠️ {len(high_comp)} keyword(s) have high competition - consider long-tail variations")
            
            # Low competition opportunities
            low_comp = comparison_df[comparison_df['Competition'] == 'Low']
            if not low_comp.empty:
                st.markdown(f"✅ {len(low_comp)} keyword(s) have low competition - prioritize these!")
            
            # Budget recommendation
            avg_budget = comparison_df['Avg Bid (RM)'].mean()
            st.markdown(f"💵 **Budget Planning**: Average CPC is RM {avg_budget:.2f} - plan accordingly")
            
            st.markdown("🎯 **Next Steps**:")
            st.markdown("• Review related keywords in each tab")
            st.markdown("• Download comparison data for reporting")
            st.markdown("• Test with small budget before scaling")
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    elif keyword_input and not search_button:
        st.info("👆 Click the 'Search' button to analyze your keywords")
    else:
        # Show example when no keywords are entered
        st.info("💡 **Example keywords to try:**\n\ndigital marketing\nonline courses\nkasut sukan\nweb design services\nsocial media management")
        
        # Show sample format
        with st.expander("ℹ️ How to enter multiple keywords"):
            st.markdown("""
            **You can enter keywords in two ways:**
            
            1. **One per line:**
            ```
            digital marketing
            online courses
            kasut sukan
            ```
            
            2. **Comma-separated:**
            ```
            digital marketing, online courses, kasut sukan
            ```
            
            **Maximum:** 5 keywords per search
            """)

# Main App
def main():
    # Header
    st.markdown('<p class="main-header">📊 Digital Marketing Analytics Dashboard</p>', unsafe_allow_html=True)
    
    # Initialize session state for menu selection
    if 'main_menu' not in st.session_state:
        st.session_state.main_menu = "Branding"
    if 'selected_platform' not in st.session_state:
        st.session_state.selected_platform = None
    
    # SIDEBAR Navigation - Simplified
    with st.sidebar:
        st.title("🎯 Navigation")
        
        # Branding Menu Button
        if st.button("🎨 **BRANDING**", use_container_width=True,
                    type="primary" if (st.session_state.main_menu == "Branding" and st.session_state.selected_platform is None) else "secondary",
                    key="branding_main"):
            st.session_state.main_menu = "Branding"
            st.session_state.selected_platform = None
            st.rerun()
        
        # Branding Platform Submenus
        if st.session_state.main_menu == "Branding":
            st.markdown("**Platforms:**")
            
            platforms = [
                ("📘 Facebook", "Facebook"),
                ("📸 Instagram", "Instagram"),
                ("🎵 TikTok", "TikTok"),
                ("▶️ YouTube", "YouTube")
            ]
            
            for icon_name, platform_name in platforms:
                if st.button(icon_name, use_container_width=True,
                            type="primary" if (st.session_state.main_menu == "Branding" and st.session_state.selected_platform == platform_name) else "secondary",
                            key=f"branding_{platform_name}"):
                    st.session_state.main_menu = "Branding"
                    st.session_state.selected_platform = platform_name
                    st.rerun()
        
        st.markdown("<div style='margin: 0.5rem 0;'></div>", unsafe_allow_html=True)
        
        # Digital Ads Menu Button
        if st.button("📢 **DIGITAL ADS**", use_container_width=True,
                    type="primary" if (st.session_state.main_menu == "Digital Ads" and st.session_state.selected_platform is None) else "secondary",
                    key="digital_ads_main"):
            st.session_state.main_menu = "Digital Ads"
            st.session_state.selected_platform = None
            st.rerun()
        
        # Digital Ads Platform Submenus
        if st.session_state.main_menu == "Digital Ads":
            st.markdown("**Platforms:**")
            
            platforms_ads = [
                ("📘 Facebook Ads", "Facebook Ads"),
                ("📸 Instagram Ads", "Instagram Ads"),
                ("🎵 TikTok Ads", "TikTok Ads"),
                ("▶️ YouTube Ads", "YouTube Ads")
            ]
            
            for icon_name, platform_name in platforms_ads:
                if st.button(icon_name, use_container_width=True,
                            type="primary" if (st.session_state.main_menu == "Digital Ads" and st.session_state.selected_platform == platform_name) else "secondary",
                            key=f"digital_ads_{platform_name}"):
                    st.session_state.main_menu = "Digital Ads"
                    st.session_state.selected_platform = platform_name
                    st.rerun()
        
        st.markdown("<div style='margin: 0.5rem 0;'></div>", unsafe_allow_html=True)
        
        # Keyword Research Menu Button
        if st.button("🔍 **KEYWORD RESEARCH**", use_container_width=True,
                    type="primary" if st.session_state.main_menu == "Keyword" else "secondary",
                    key="keyword_main"):
            st.session_state.main_menu = "Keyword"
            st.session_state.selected_platform = None
            st.rerun()
        
        st.markdown("---")
        
        # Current View Info
        if st.session_state.main_menu == "Keyword":
            st.info(f"**📍 Current View:**\n\nKeyword Research")
        else:
            st.info(f"**📍 Current View:**\n\n{st.session_state.main_menu}\n\n{st.session_state.selected_platform if st.session_state.selected_platform else 'All Platforms Overview'}")
    
    # Display content based on selection
    if st.session_state.main_menu == "Keyword":
        # Show Keyword Research Tool
        display_keyword_research()
    elif st.session_state.selected_platform is None:
        # Show all platforms overview (default)
        display_all_platforms_overview(st.session_state.main_menu)
    else:
        # Show specific platform
        # Map "Facebook Ads" back to "Facebook" for data generation
        platform_name = st.session_state.selected_platform.replace(" Ads", "")
        display_single_platform(st.session_state.main_menu, platform_name)
    
    # Footer
    st.markdown("---")
    st.caption("Dashboard Demo - Digital Marketing Analytics with AI Insights")

if __name__ == "__main__":
    main()
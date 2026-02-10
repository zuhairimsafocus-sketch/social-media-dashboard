# Digital Marketing Analytics Dashboard

Dashboard demo untuk client yang buat digital marketing dengan AI-powered insights.

## 🎯 Features

### 1. Struktur Dashboard
- **2 Menu Utama:**
  - Branding (Organic Marketing)
  - Digital Ads (Paid Marketing)

- **4 Platform untuk setiap menu:**
  - YouTube
  - Facebook
  - Instagram
  - TikTok

### 2. Metrics

#### Branding Metrics (Organic):
- Total Reach
- Engagement Rate (%)
- Total Views
- Website Clicks
- Follower Growth
- Impressions
- Likes, Comments, Shares, Saves
- Profile Visits

#### Digital Ads Metrics (Paid):
- Total Spend (RM)
- Total Revenue (RM)
- ROAS (Return on Ad Spend)
- CPA (Cost Per Acquisition)
- CTR (Click-Through Rate)
- CPM (Cost Per Mille)
- CPC (Cost Per Click)
- Conversion Rate

### 3. Visualizations
- **Scorecards** - Key metrics overview
- **Line Charts** - Trend analysis (90 days)
- **Bar Charts** - Content/Ad type performance
- **Data Tables** - Top 10 performing content
- **Platform Comparison** - Cross-platform analysis

### 4. AI Insights
- Auto analyze performance trends
- Recommendations berdasarkan data
- Platform comparison insights
- Content optimization suggestions

## 🚀 Setup & Installation

### Prerequisites
- Python 3.8 atau lebih tinggi
- pip (Python package manager)

### Installation Steps

1. **Clone atau download files ke folder anda**

2. **Navigate ke folder project:**
```bash
cd path/to/your/folder
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

### Jika ada error dengan pip, cuba:
```bash
pip install --break-system-packages -r requirements.txt
```

## 📱 Cara Run Dashboard

### Method 1: Terminal/Command Prompt
```bash
streamlit run dashboard_app.py
```

### Method 2: VS Code
1. Open folder dalam VS Code
2. Open Terminal dalam VS Code (Ctrl + `)
3. Run command:
```bash
streamlit run dashboard_app.py
```

Dashboard akan automatically open dalam browser anda di `http://localhost:8501`

## 📊 Cara Guna Dashboard

### 1. Navigation Sidebar
- Pilih category: **Branding** atau **Digital Ads**
- Pilih platform: YouTube, Facebook, Instagram, atau TikTok
- Tick "Show Platform Comparison" untuk compare semua platform

### 2. Main Dashboard View
- **Scorecards** - Metrics overview at the top
- **Trend Chart** - Performance trend over 90 days
- **Content Performance** - Bar chart comparing content/ad types
- **Top Content Table** - Top 10 performing content/ads

### 3. AI Insights Section
- **Key Insights** (Blue box) - Auto analysis of performance
- **Recommendations** (Orange box) - AI suggestions for improvement

### 4. Platform Comparison (optional)
- Tick checkbox untuk enable
- Compare metrics across all 4 platforms
- Visual charts untuk easy comparison
- AI insights untuk cross-platform strategy

## 📁 File Structure
```
project/
│
├── dashboard_app.py      # Main application file
├── requirements.txt      # Python dependencies
└── README.md            # Documentation (this file)
```

## 🔧 Customization

### Modify Mock Data:
Edit function `generate_mock_data()` dalam dashboard_app.py:
- Line 71: Adjust date range
- Line 74-91: Branding metrics ranges
- Line 93-106: Digital Ads metrics ranges

### Change Number of Records:
Default: 1000 records per platform
Modify: `generate_mock_data(main_menu, platform, 1000)` 
Change 1000 to any number anda nak

### Add More Platforms:
Edit line 233 & 496:
```python
["YouTube", "Facebook", "Instagram", "TikTok", "NewPlatform"]
```

### Customize AI Insights:
Edit function `generate_ai_insights()` (line 118-214)

## 💡 Tips

1. **Performance**: Dashboard menggunakan `@st.cache_data` untuk optimize loading
2. **Data Refresh**: Reload page atau change selection untuk refresh data
3. **Export**: Klik kanan pada chart > Save as PNG untuk export visualizations
4. **Mobile View**: Dashboard responsive untuk mobile devices

## 🐛 Troubleshooting

### Error: "streamlit command not found"
```bash
pip install streamlit --upgrade
```

### Error: "ModuleNotFoundError"
Install semua dependencies:
```bash
pip install -r requirements.txt
```

### Port Already in Use:
Run dengan port berbeza:
```bash
streamlit run dashboard_app.py --server.port 8502
```

### Dashboard Tidak Load:
1. Check terminal untuk error messages
2. Ensure semua dependencies installed
3. Try restart terminal dan run lagi

## 📈 Data Information

- **Total Mock Records**: 1000+ entries per platform
- **Date Range**: 90 days (3 months) dari current date
- **Update Frequency**: Real-time (mock data regenerates on page load)
- **Platforms Covered**: 4 (YouTube, Facebook, Instagram, TikTok)
- **Metrics**: 15+ metrics per category

## 🎨 Dashboard Sections

1. **Header** - Title and main navigation
2. **Metrics Cards** - Quick overview of key KPIs
3. **Trend Analysis** - Line charts for time-series data
4. **Performance Comparison** - Bar charts by content/ad type
5. **Top Performers** - Data table with best content
6. **AI Insights** - Automated analysis and recommendations
7. **Platform Comparison** - Cross-platform analytics (optional)

## 📞 Support

Untuk questions atau issues:
1. Check documentation atas
2. Review code comments dalam dashboard_app.py
3. Google error messages untuk solutions

## 🔄 Next Steps

Untuk production use:
1. Replace mock data dengan real API data (Facebook API, YouTube Analytics API, etc.)
2. Add authentication
3. Connect to database
4. Add export functionality (PDF, Excel)
5. Implement real AI/ML models untuk insights

## ⚡ Quick Start Checklist

- [ ] Python installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Files dalam same folder
- [ ] Run `streamlit run dashboard_app.py`
- [ ] Dashboard opens dalam browser
- [ ] Navigate dan explore features

Selamat mencuba! 🚀

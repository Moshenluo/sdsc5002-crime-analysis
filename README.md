# Chicago Crime Data 2024 - Exploratory Data Analysis
# 芝加哥犯罪数据 2024 - 探索性数据分析

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 📖 Project Overview / 项目概述

This project performs comprehensive exploratory data analysis (EDA) on 2024 Chicago Crime Data, including data exploration, statistical summaries, visualizations, and pattern recognition.

本项目对 2024 年芝加哥犯罪数据进行全面的探索性数据分析，包括数据探索、统计摘要、可视化和模式识别。

---

## 📊 Dataset / 数据集

| Attribute / 属性 | Value / 值 |
|----------------|-----------|
| **Records / 记录数** | 92,598 crime incidents |
| **Time Range / 时间范围** | Jan-May, Nov-Dec 2024 |
| **Variables / 变量数** | 22 columns |
| **Data Type / 数据类型** | CSV |

---

## 🎯 Analysis Components / 分析部分

### 1. Data Loading & Initial Check / 数据加载与初步检查
- Load and validate dataset
- Display basic information about data shape and memory usage

### 2. Data Overview / 数据概览
- Display first few rows
- List all column names and data types
- Statistical summary of numerical and categorical variables

### 3. Missing Value Analysis / 缺失值分析
- Identify columns with missing values
- Calculate missing value percentages
- Visualize missing value patterns with bar charts and heatmaps

### 4. Descriptive Statistics / 描述性统计
- Statistical summary of numerical variables (mean, median, std, skewness, kurtosis)
- Frequency distribution of categorical variables
- Value counts and unique value analysis

### 5. Data Distribution Visualization / 数据分布可视化
- Histograms for numerical variables
- Bar charts for categorical variable frequencies
- Visual exploration of data patterns

### 6. Time Series Analysis / 时间序列分析
- **Monthly Analysis**: Crime counts by month
- **Weekday Analysis**: Crime patterns across days of the week
- **Hourly Analysis**: Crime distribution by time of day
- **Daily Trend**: Time series showing daily crime counts

### 7. Relationship Analysis / 关系分析
- Correlation matrix heatmap for numerical variables
- Identify strong correlations between variables

### 8. Crime Type Analysis / 犯罪类型分析
- **Distribution Pie Chart**: Showing proportions
- **Arrest Rates by Crime Type**: Arrest rate analysis
- **Location Analysis**: Top 15 crime locations
- **Domestic Violence Analysis**: Classification statistics

### 9. Geographic & Regional Analysis / 地理和区域分析
- **District Analysis**: Crime counts by police district
- **Ward Analysis**: Top 15 wards
- **Community Analysis**: Top 15 communities
- **Beat Analysis**: Top 15 police beats

### 10. Crime Type vs Time Relationship / 犯罪类型与时间关系
- **Crime Type by Month**: Top 5 crime types by month
- **Crime Type by Weekday**: Distribution across week
- **Crime Type by Hour**: Heatmap showing hourly distribution
- **FBI Code Analysis**: Crime distribution by FBI classification

### 11. Advanced Analysis: Crime Patterns / 高级分析：犯罪模式
- **Weekday-Hour Heatmap**: Combined analysis
- **Arrest Rate by Hour**: Arrest rates by time of day
- **Crime Type-Location Relationship**: Heatmap
- **Monthly Trends**: Time series trends for top 5 crime types

---

## 🛠️ Technologies Used / 使用的技术

| Technology / 技术 | Purpose / 用途 |
|-----------------|---------------|
| **Python** | Programming language |
| **Pandas** | Data manipulation and analysis |
| **NumPy** | Numerical computing |
| **Matplotlib** | Basic plotting |
| **Seaborn** | Statistical visualization |
| **Jupyter Notebook** | Interactive analysis |

---

## 📁 Project Structure / 项目结构

```
sdsc5002-crime-analysis/
├── 📓 EDA_2024.ipynb              # Main analysis notebook
├── 📓 data_analysis.ipynb         # Additional analysis notebook
├── 🐍 data_analysis.py            # Python script version
├── 📊 plots/                      # Visualization outputs
│   ├── crime_by_month_2024.png
│   ├── crime_by_hour_2024.png
│   ├── correlation_matrix_2024.png
│   └── ... (12 visualization files)
├── 📄 README.md                   # This file
└── 📄 requirements.txt            # Python dependencies
```

---

## 🚀 Quick Start / 快速开始

### 1. Clone Repository / 克隆仓库

```bash
git clone https://github.com/Moshenluo/sdsc5002-crime-analysis.git
cd sdsc5002-crime-analysis
```

### 2. Create Virtual Environment / 创建虚拟环境

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies / 安装依赖

```bash
pip install -r requirements.txt
```

### 4. Run Analysis / 运行分析

**Option A: Jupyter Notebook (Recommended)**
```bash
jupyter notebook EDA_2024.ipynb
```

**Option B: Python Script**
```bash
python data_analysis.py
```

---

## 📊 Visualizations / 可视化图表

The project includes 12+ visualization files in the `plots/` folder:

| Visualization / 图表 | Description / 描述 |
|---------------------|------------------|
| **Missing Values Heatmap** | Missing value patterns |
| **Crime by Month** | Monthly crime trends |
| **Crime by Hour** | Hourly distribution |
| **Crime by Weekday** | Weekly patterns |
| **Correlation Matrix** | Variable correlations |
| **FBI Code Frequency** | Crime type distribution |
| **Numeric Distributions** | Variable distributions |
| **Daily Trend** | Time series analysis |

---

## 📈 Key Findings / 主要发现

### Crime Statistics / 犯罪统计
- **Total Crimes**: 92,598 incidents
- **Most Common**: Theft, Battery, Criminal Damage
- **Arrest Rate**: ~20% overall
- **Peak Hours**: Evening hours (6-10 PM)

### Time Patterns / 时间模式
- **Busiest Month**: Varies by crime type
- **Busiest Day**: Typically weekends
- **Busiest Hour**: Evening rush hours

### Geographic Patterns / 地理模式
- **High Crime Areas**: Downtown, South Side
- **Low Crime Areas**: Residential neighborhoods

---

## 📝 Usage Instructions / 使用说明

### Run Complete Analysis / 运行完整分析

1. Open `EDA_2024.ipynb` in Jupyter Notebook or JupyterLab
2. Ensure data file is in the same directory
3. Run all cells sequentially
4. All visualizations will display inline

### View Pre-generated Plots / 查看预生成图表

```bash
# View all plots
ls plots/

# Open specific plot
open plots/crime_by_month_2024.png  # Mac
xdg-open plots/crime_by_month_2024.png  # Linux
```

---

## ⚠️ Notes / 注意事项

- Dataset only includes Jan-May and Nov-Dec 2024 (Jun-Oct unavailable)
- All visualizations display inline in notebook
- All text and labels are in English
- Analysis focuses on descriptive statistics and pattern recognition

---

## 📄 License / 许可证

This project is licensed under the MIT License.

本项目采用 MIT 许可证。

---

## 👤 Author / 作者

**Student ID:** 72540564
**Course:** SDSC5002 - Data Analysis
**Institution:** City University

---

## 📧 Contact / 联系方式

**GitHub:** https://github.com/Moshenluo
**Repository:** https://github.com/Moshenluo/sdsc5002-crime-analysis

---

**⭐ If you find this analysis helpful, please give it a star!**

**⭐ 如果觉得这个分析有帮助，请给一个 Star！**

---

*Last updated: 2026-03-13*
*最后更新：2026-03-13*

# Unemployment Rate Analysis (1999-2020)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![Data Analysis](https://img.shields.io/badge/Data%20Analysis-Pandas-green.svg)](https://pandas.pydata.org/)

## Table of Contents

- [Overview](#overview)
- [Key Insights](#key-insights)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Data Sources](#data-sources)
- [Methodology](#methodology)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Visualizations](#visualizations)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)
- [Acknowledgments](#acknowledgments)

## Overview

This project delivers a comprehensive analysis of unemployment rate trends in the United States spanning from 1999 to 2020. Leveraging Python for robust data processing and visualization, complemented by an interactive web dashboard, the initiative examines structural shifts in the labor market across two decades. The analysis underscores periods of economic stability juxtaposed with subsequent volatility, providing valuable insights into long-term workforce dynamics and economic indicators.

The project serves as a demonstration of data science skills, including data manipulation, statistical analysis, and interactive visualization techniques. It is designed for educational purposes, portfolio presentation, and as a reference for economic trend analysis.

## Key Insights

### 1. Era of Stability (1999-2013)
- **Unemployment Rate Range:** 3.54% to 3.82%
- **Duration:** 14 years
- **Observation:** The economy exhibited remarkable consistency with minimal volatility, indicating stable workforce participation and economic predictability. This period reflects a balanced labor market with low unemployment fluctuations.

### 2. Inflection Point (2014)
- **Change:** From 3.7% in 2013 to 4.56% in 2014
- **Significance:** Marked the beginning of a new, more volatile economic phase, deviating from the previous decade-long trend. This shift signals the onset of external economic pressures.

### 3. Acute Surge (2016-2020)
- **Peak Rate:** 9.01% in 2020
- **Trend:** Accelerated from 7.06% in 2016
- **Observation:** The rate more than doubled compared to the 2013 baseline, reflecting extreme economic pressures likely influenced by global events such as the COVID-19 pandemic.

## Features

- **Interactive Dashboard:** Web-based interface with dynamic charts, filters, and real-time interactions for exploratory data analysis.
- **Static Visualizations:** High-resolution charts generated using Python libraries, optimized for reports, presentations, and publications.
- **Dark Forest Theme:** Consistent aesthetic design across all visualizations, incorporating glassmorphism effects for a professional and immersive experience.
- **Comprehensive Metrics:** Includes trend analysis, year-over-year changes, summary statistics, and key performance indicators.
- **Responsive Design:** Optimized for various screen sizes and devices.
- **Data Filtering:** Decade and year-range filters for customized analysis views.

## Requirements

### System Requirements
- Operating System: Windows, macOS, or Linux
- Web Browser: Modern browser with JavaScript enabled (Chrome, Firefox, Safari, Edge)
- Disk Space: Minimum 50 MB for project files and generated visualizations

### Software Dependencies
- Python 3.7 or higher
- Web browser for dashboard viewing
- Microsoft Excel or compatible software for data file access (optional)

### Python Packages
- `pandas>=1.0.0`: Data manipulation and analysis
- `matplotlib>=3.0.0`: Plotting and visualization
- `seaborn>=0.10.0`: Statistical data visualization
- `numpy>=1.18.0`: Numerical operations

## Installation

### Prerequisites
Ensure Python 3.7+ is installed on your system. You can download it from [python.org](https://www.python.org/downloads/).

### Setup
1. **Clone or Download the Repository:**
   ```bash
   git clone https://github.com/yourusername/unemployment-analysis.git
   cd unemployment-analysis
   ```
   Or download and extract the ZIP file.

2. **Install Dependencies:**
   ```bash
   pip install pandas matplotlib seaborn numpy
   ```
   For virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install pandas matplotlib seaborn numpy
   ```

3. **Verify Data File:**
   Ensure `Unemployment Rate.xlsx` is present in the project root directory.

## Usage

### Generating Static Visualizations
Execute the Python script to produce static charts:
```bash
python generate_visuals.py
```

**Output Files:**
- `unemployment_trend.png`: Long-term trend line chart with stability and spike annotations
- `unemployment_change.png`: Year-over-year percentage point change bar chart
- `summary_analysis_v1.png`: Executive summary composite with key metrics
- `summary_analysis_v2.png`: Detailed analysis of post-2014 escalation

### Viewing the Interactive Dashboard
1. Open `index.html` in a web browser.
2. Use the filter controls to select specific decades or year ranges.
3. Interact with the chart for detailed data exploration.
4. Click "Reset View" to return to the full dataset.

**Dashboard Features:**
- Real-time chart updates based on filters
- Hover tooltips for precise data points
- Responsive design for mobile and desktop
- Glassmorphism UI with dark forest theming

## Data Sources

- **Primary Dataset:** `Unemployment Rate.xlsx` - Annual unemployment rates from 1999 to 2020
- **Data Format:** Excel spreadsheet with columns for Year and Unemployment rate (%)
- **Source Attribution:** Data derived from official U.S. Bureau of Labor Statistics (BLS) records
- **Data Integrity:** Original data preserved; no modifications made for analysis
- **Update Frequency:** Static dataset; for current data, refer to BLS website

## Methodology

1. **Data Acquisition:** Import Excel data using pandas for structured analysis.
2. **Data Cleaning:** Sort by year, handle missing values, and validate data integrity.
3. **Exploratory Analysis:** Calculate summary statistics, identify trends, and detect anomalies.
4. **Visualization Development:**
   - Static plots: Custom matplotlib/seaborn with Dark Forest color palette
   - Interactive dashboard: Chart.js implementation with HTML/CSS
5. **Theming Application:** Consistent color scheme and styling across all outputs.
6. **Validation:** Cross-reference calculations and ensure visual accuracy.

**Analytical Techniques:**
- Time series analysis
- Year-over-year change calculations
- Statistical summarization (mean, max, min)
- Visual storytelling through annotated charts

## Technologies Used

### Core Technologies
- **Programming Language:** Python 3.7+
- **Data Processing:** Pandas
- **Visualization:** Matplotlib, Seaborn
- **Numerical Computing:** NumPy

### Web Technologies
- **Frontend:** HTML5, CSS3, JavaScript
- **Charting Library:** Chart.js
- **Styling:** Custom CSS with CSS Variables
- **Effects:** Backdrop-filter for glassmorphism

### Development Tools
- **Version Control:** Git
- **Documentation:** Markdown
- **Data Format:** Excel (.xlsx)



## Visualizations

### Interactive Dashboard
![Dashboard Overview](visuals/dashboard_screenshot.png)
*Figure 1: Executive Dashboard with Glassmorphism UI and Filter Controls*

![Chart Detail](visuals/chart_detail.png)
*Figure 2: Interactive Trend Analysis with Hover Tooltips*

### Static Visualizations

#### Comprehensive Summary
![Summary Analysis](visuals/summary_analysis_v1.png)
*Figure 3: Multi-metric Executive Summary with Key Statistics and Annotations*

#### Post-2014 Detail
![Spike Detail](visuals/summary_analysis_v2.png)
*Figure 4: Focused Analysis of the Critical Escalation Period (2014-2020)*

#### Long-term Trend
![Trend Line](visuals/unemployment_trend.png)
*Figure 5: Historical Line Chart (1999-2020) with Period Shading*

## Configuration

### Customization Options
- **Color Theme:** Modify CSS variables in `index.html` for custom theming
- **Chart Parameters:** Adjust Chart.js options in the JavaScript section
- **Data Range:** Update filters in the dashboard for different time periods

### Environment Variables
No environment variables required. All configuration is handled through code constants.

## Troubleshooting

### Common Issues
1. **Import Errors:** Ensure all Python packages are installed correctly.
   ```bash
   pip list | grep -E "(pandas|matplotlib|seaborn|numpy)"
   ```

2. **Data File Not Found:** Verify `Unemployment Rate.xlsx` is in the project root.

3. **Dashboard Not Loading:** Check browser console for JavaScript errors. Ensure Chart.js CDN is accessible.

4. **Visualization Errors:** Confirm matplotlib backend is set correctly for your system.

### Performance Tips
- Use a virtual environment to avoid package conflicts
- Close other applications when generating visualizations
- Use high-resolution displays for best dashboard experience

## Contributing

We welcome contributions to enhance this project!

### How to Contribute
1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and test thoroughly
4. Commit with descriptive messages: `git commit -m "Add feature description"`
5. Push to your branch: `git push origin feature-name`
6. Submit a Pull Request

### Guidelines
- Follow PEP 8 style guidelines for Python code
- Update documentation for any new features
- Test visualizations across different screen sizes
- Maintain the Dark Forest theme consistency

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

For questions or feedback, please contact:
- **Name**: Godwin Akachukwu
- **Email**: ggodsvessel@gmail.com
- **LinkedIn**: [linkedin.com/in/godwingodsvessel](www.linkedin.com/in/godwingodsvessel)

## Acknowledgments

- **Data Source:** U.S. Bureau of Labor Statistics for providing comprehensive economic data
- **Inspiration:** Driven by the importance of data-driven storytelling in economic analysis
- **Design Philosophy:** Dark Forest aesthetic inspired by immersive data experiences
- **Community:** Thanks to the open-source community for powerful tools like Pandas, Matplotlib, and Chart.js

---

*Last Updated: January 2026*

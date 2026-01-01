import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Create a directory for visuals if it doesn't exist
output_dir = "visuals"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Load data
df = pd.read_excel('Unemployment Rate.xlsx')
df = df.sort_values('Year')

# Define Dark Forest Theme Palette
COLORS = {
    'bg': '#0B130E',        # Deep Dark Green
    'card': '#142118',      # Slightly lighter green for "cards"
    'accent': '#00FF41',    # Neon Green
    'line': '#2D5A27',      # Forest Green
    'text': '#E0E7E1',      # Off-white green
    'highlight': '#FFBF00'  # Amber for highlights
}

def set_dark_forest_style():
    plt.rcParams['figure.facecolor'] = COLORS['bg']
    plt.rcParams['axes.facecolor'] = COLORS['bg']
    plt.rcParams['axes.edgecolor'] = COLORS['line']
    plt.rcParams['axes.labelcolor'] = COLORS['text']
    plt.rcParams['xtick.color'] = COLORS['text']
    plt.rcParams['ytick.color'] = COLORS['text']
    plt.rcParams['grid.color'] = COLORS['line']
    plt.rcParams['font.family'] = 'sans-serif'

def save_plot(filename):
    plt.savefig(os.path.join(output_dir, filename), facecolor=COLORS['bg'], bbox_inches='tight', dpi=300)
    plt.close()

# 1. Yearly Trend Line Chart
def plot_trend():
    set_dark_forest_style()
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=df, x='Year', y='Unemployment', color=COLORS['accent'], linewidth=3, marker='o', markersize=8)
    
    # Shade stable vs spike periods
    plt.axvspan(1999, 2013, color=COLORS['card'], alpha=0.3, label='Stability Period')
    plt.axvspan(2013, 2020, color='#2D1B1B', alpha=0.3, label='Rapid Increase')
    
    plt.title('Unemployment Rate Trend (1999-2020)', color=COLORS['accent'], fontsize=20, pad=20)
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Unemployment Rate (%)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.3)
    plt.xticks(df['Year'], rotation=45)
    plt.legend(facecolor=COLORS['card'], edgecolor=COLORS['line'], labelcolor=COLORS['text'])
    save_plot('unemployment_trend.png')

# 2. Year-over-Year Change Bar Chart
def plot_yoy_change():
    set_dark_forest_style()
    df['Change'] = df['Unemployment'].diff()
    plt.figure(figsize=(12, 6))
    
    # Color bars based on increase/decrease
    colors = [COLORS['accent'] if x >= 0 else COLORS['highlight'] for x in df['Change']]
    sns.barplot(data=df, x='Year', y='Change', palette=colors)
    
    plt.title('Year-over-Year Percentage Point Change', color=COLORS['accent'], fontsize=18, pad=20)
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Change (p.p.)', fontsize=12)
    plt.xticks(rotation=45)
    save_plot('unemployment_change.png')

# 3. Summary Image (Composite Dashboard-like View)
def plot_summary():
    set_dark_forest_style()
    fig = plt.figure(figsize=(16, 10))
    
    # Title
    fig.suptitle('EXECUTIVE SUMMARY: UNEMPLOYMENT ANALYSIS 1999-2020', color=COLORS['accent'], fontsize=24, y=0.95)
    
    # Subplot 1: Big Number Stats
    ax1 = plt.subplot2grid((3, 3), (0, 0), colspan=1)
    ax1.set_axis_off()
    ax1.text(0.5, 0.7, f"{df['Unemployment'].mean():.2f}%", color=COLORS['accent'], fontsize=40, ha='center', fontweight='bold')
    ax1.text(0.5, 0.4, "AVERAGE RATE", color=COLORS['text'], fontsize=14, ha='center')
    
    ax2 = plt.subplot2grid((3, 3), (0, 1), colspan=1)
    ax2.set_axis_off()
    ax2.text(0.5, 0.7, f"{df['Unemployment'].max():.2f}%", color='#FF4B4B', fontsize=40, ha='center', fontweight='bold')
    ax2.text(0.5, 0.4, "MAX RATE (2020)", color=COLORS['text'], fontsize=14, ha='center')
    
    ax3 = plt.subplot2grid((3, 3), (0, 2), colspan=1)
    ax3.set_axis_off()
    ax3.text(0.5, 0.7, f"+143%", color=COLORS['highlight'], fontsize=40, ha='center', fontweight='bold')
    ax3.text(0.5, 0.4, "SPIKE SINCE 2013", color=COLORS['text'], fontsize=14, ha='center')

    # Subplot 2: Full Trend
    ax4 = plt.subplot2grid((3, 3), (1, 0), colspan=3, rowspan=2)
    sns.lineplot(data=df, x='Year', y='Unemployment', color=COLORS['accent'], linewidth=4, ax=ax4)
    ax4.fill_between(df['Year'], df['Unemployment'], color=COLORS['accent'], alpha=0.1)
    
    # Insights Annotations
    ax4.annotate('Era of Stability\n(Avg ~3.7%)', xy=(2006, 3.65), xytext=(2002, 5),
                 color=COLORS['text'], arrowprops=dict(arrowstyle='->', color=COLORS['text']), fontsize=12)
    
    ax4.annotate('CRITICAL SPIKE\nStructural Change?', xy=(2017, 8.39), xytext=(2014, 8),
                 color=COLORS['highlight'], arrowprops=dict(arrowstyle='->', color=COLORS['highlight']), fontweight='bold', fontsize=12)

    ax4.set_title('Unemployment Trajectory Over Two Decades', color=COLORS['text'], fontsize=16)
    ax4.grid(True, linestyle=':', alpha=0.2)
    
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    save_plot('summary_analysis_v1.png')

# 4. Detailed Spike Analysis
def plot_spike_detail():
    recent = df[df['Year'] >= 2014]
    set_dark_forest_style()
    plt.figure(figsize=(10, 6))
    sns.barplot(data=recent, x='Year', y='Unemployment', color=COLORS['line'], edgecolor=COLORS['accent'])
    
    plt.title('Post-2014 Crisis: Yearly Escalation', color=COLORS['accent'], fontsize=18, pad=20)
    plt.ylabel('Unemployment %', fontsize=12)
    for i, v in enumerate(recent['Unemployment']):
        plt.text(i, v + 0.1, f"{v}%", color=COLORS['text'], ha='center', fontweight='bold')
    
    save_plot('summary_analysis_v2.png')

if __name__ == "__main__":
    plot_trend()
    plot_yoy_change()
    plot_summary()
    plot_spike_detail()
    print("Visualizations generated successfully in /visuals directory.")

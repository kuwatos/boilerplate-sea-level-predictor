import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')
    years = df['Year']
    sea_levels = df['CSIRO Adjusted Sea Level']

    # Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(years, sea_levels)

    # Create first line of best fit using all measured years
    full_fit = linregress(years, sea_levels)
    full_years = range(int(years.min()), 2051)
    full_predictions = [
        full_fit.slope * year + full_fit.intercept for year in full_years
    ]
    plt.plot(full_years, full_predictions)

    # Create second line of best fit using measurements from 2000 onward
    recent = df.loc[df['Year'] >= 2000]
    recent_fit = linregress(recent['Year'], recent['CSIRO Adjusted Sea Level'])
    recent_years = range(2000, 2051)
    recent_predictions = [
        recent_fit.slope * year + recent_fit.intercept for year in recent_years
    ]
    plt.plot(recent_years, recent_predictions)

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()
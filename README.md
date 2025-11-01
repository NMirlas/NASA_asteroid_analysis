# NASA Asteroid Data Analysis

A Python project that analyzes NASA’s Near-Earth Object (asteroid) dataset.  
The code loads, cleans, and visualizes real data about asteroids approaching Earth.

Developed as part of the Open University course **20606 – Programming and Data Analysis in Python**.

## Main Functions
- Load and clean data (remove duplicates, filter by year > 1999)
- Find the brightest and closest asteroids
- Count asteroids per orbit ID
- Compare diameters above and below average
- Create visualizations using matplotlib

## Technologies
Python, pandas, numpy, matplotlib, scipy

## How to Run
1. Place `nasa.csv` in the project folder  
2. Install dependencies:
   ```bash
   pip install pandas numpy matplotlib scipy
   ```
3. Run:
   ```bash
   python nasa_asteroid_ds_noam.py
   ```
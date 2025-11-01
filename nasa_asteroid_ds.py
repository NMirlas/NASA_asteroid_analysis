import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from scipy import stats
import os

"""
    load_data is loading the data into a variable for us to be able to analyse it 

    :param
    file_name (str): The name of the CSV file to load.

    :return
    dataframe or None: A dataframe containing the CSV data, or None and printing an error message if the file does not exist.
    """
def load_data(file_name):
    not_is_file = "File does not exist."
    current = os.getcwd()
    file_path = os.path.join(current, file_name)
    if not os.path.isfile(file_path):
        print(not_is_file)
        return None
    try:
        df = pd.read_csv(file_path, low_memory=False)
    except Exception as e:
        print(f"Error loading file: {e}")
        return None

    return df

"""
    mask_data is for Cleansing and filtering the saved dataframe to be able to show insights.
    steps:
    - Removes duplicate rows.
    - Filters asteroids with a close approach date after 1999.

    :param
    df (dataframe): The input dataframe to process.

    :return
    dataframe: The cleaned and filtered dataframe.
    """
def mask_data(df):
    if df is None or df.empty:
        print("Empty or invalid DataFrame provided.")
        return pd.DataFrame()

    df = df.drop_duplicates()
    if 'Close Approach Date' not in df.columns:
        print("Missing 'Close Approach Date' column.")
        return pd.DataFrame()

    df['Close Approach Date'] = pd.to_datetime(df['Close Approach Date'], errors='coerce')
    df = df[df['Close Approach Date'].dt.year > 1999]
    return df.dropna(subset=['Close Approach Date'])


"""
    data_details extracting key details about the dataframe.
    steps:
    - Removes specified columns.
    - Returns a tuple containing row count, column count, and column names.

    :param
    df (dataframe): The input dataframe to analyze.

    :return
    tuple: (number of rows, number of columns, list of column names).
    """
def data_details(df):
    if df is None or df.empty:
        print("Empty or invalid DataFrame provided.")
        return (0, 0, [])

    for col in ['Orbiting Body', 'Neo Reference ID', 'Equinox']:
        if col not in df.columns:
            print(f"Missing column: {col}")
            return (0, 0, [])

    df = df.drop(['Orbiting Body', 'Neo Reference ID', 'Equinox'], axis=1)
    return (df.shape[0], df.shape[1], list(df.columns))

"""
    this functions finds the asteroid with the maximum absolute magnitude.

    :param
    df (dataframe): The input dataframe to analyze.

    :return
    tuple: (asteroid name, maximum absolute magnitude).
    """
def max_absolute_magnitude(df):
    if df is None or df.empty or 'Absolute Magnitude' not in df.columns:
        print("Invalid DataFrame or missing 'Absolute Magnitude' column.")
        return (None, None)

    data_frame = df.loc[df['Absolute Magnitude'] == df['Absolute Magnitude'].max(), ['Name', 'Absolute Magnitude']]
    if data_frame.empty:
        return (None, None)

    return tuple(data_frame.iloc[0])

"""
    this function finds the closest asteroid to Earth and returns its name.

    :param:
    df (dataframe): The input dataframe to analyze.

    :return
    str: The name of the closest asteroid to Earth.
    """
def closest_to_earth(df):
    if df is None or df.empty or 'Miss Dist.(kilometers)' not in df.columns:
        print("Invalid DataFrame or missing 'Miss Dist.(kilometers)' column.")
        return None

    df = df.sort_values('Miss Dist.(kilometers)')
    return df.iloc[0]['Name'] if not df.empty else None

"""
    common_orbit counts the number of asteroids per orbit ID.

    :param
    df (dataframe): The input dataframe to analyze.

    :return
    dict: A dictionary with Orbit ID as keys and the number of asteroids as values.
    """
def common_orbit(df):
    if df is None or df.empty or 'Orbit ID' not in df.columns:
        print("Invalid DataFrame or missing 'Orbit ID' column.")
        return {}

    count = df.groupby('Orbit ID')['Name'].count()
    return count.to_dict()

"""
    this function counts the amount of asteroids with a maximum diameter above the mean.

    :param
    df (dataframe): The input dataframe to analyze.

    :return
    int: The count of asteroids with max diameter greater than the mean.
    """
def min_max_diameter(df):
    if df is None or df.empty or 'Est Dia in KM(max)' not in df.columns:
        print("Invalid DataFrame or missing 'Est Dia in KM(max)' column.")
        return 0

    avg = df['Est Dia in KM(max)'].mean()
    count = (df['Est Dia in KM(max)'] > avg).sum()
    return count


"""
    creates a Plot  histogram of asteroid diameters.

    :param
    df: The input dataframe to visualize.

    :return
    None
    """
def plt_hist_diameter(df):
    required_columns = ['Neo Reference ID', 'Est Dia in KM(min)', 'Est Dia in KM(max)']
    if df is None or df.empty or not all(col in df.columns for col in required_columns):
        print("Invalid DataFrame or missing required columns.")
        return

    asteroid_diameters = df[required_columns].copy()
    asteroid_diameters['mean_diameter'] = (asteroid_diameters['Est Dia in KM(min)'] + asteroid_diameters['Est Dia in KM(max)']) / 2

    plt.figure(figsize=(10, 6))
    plt.hist(asteroid_diameters['mean_diameter'], bins=100, color='purple', edgecolor='black', alpha=0.7)
    plt.xlabel('Mean Diameter (km)')
    plt.ylabel('Number of Asteroids')
    plt.title('Distribution of Asteroid Diameters')
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.show()


"""
    creates a histogram of asteroid orbit intersections.

    :param
    df (dataframe): The input dataframe to visualize.

    :return
    None
    """
def plt_hist_common_orbit(df):
    if df is None or df.empty or 'Minimum Orbit Intersection' not in df.columns:
        print("Invalid DataFrame or missing 'Minimum Orbit Intersection' column.")
        return

    min_orbit = df['Minimum Orbit Intersection'].min()
    max_orbit = df['Minimum Orbit Intersection'].max()
    bin_edges = np.linspace(min_orbit, max_orbit, 11)  # 11 edges to create 10 bins

    plt.figure(figsize=(10, 6))
    plt.hist(df['Minimum Orbit Intersection'], bins=bin_edges, edgecolor='black')
    plt.xlabel('Minimum Orbit Intersection')
    plt.ylabel('Number of Asteroids')
    plt.title('Distribution of Asteroid Orbits')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()


"""
    creates a pie chart of hazardous vs non-hazardous asteroids.

    :param
    df (dataframe): The input dataframe to visualize.

    :return
    None
    """
def plt_pie_hazard(df):
    count = df['Hazardous'].value_counts()
    labels = ['Non Hazardous', 'Hazardous']
    values = [count.get(False, 0), count.get(True, 0)]
    plt.figure(figsize=(6, 6))
    plt.pie(values, labels=labels, autopct='%1.1f%%', startangle=90, colors=['purple', 'pink'])
    plt.title('Hazardous Scale')
    plt.show()

"""
    creates a scatter plot and linear regression of asteroid miss distance vs velocity.

    :param
    df (dataframe): The input dataframe to analyze and visualize.

    :return
    None
    """
def plt_linear_motion_magnitude(df):
    miss_distance = df['Miss Dist.(kilometers)']
    velocity = df['Miles per hour']

    plt.figure(figsize=(8, 6))
    plt.scatter(miss_distance, velocity, color='blue', alpha=0.6, edgecolor='black')

    slope, intercept, r_value, p_value, std_err = stats.linregress(miss_distance, velocity)

    if p_value < 0.05:
        plt.plot(miss_distance, slope * miss_distance + intercept, color='red', label=f'Linear Fit (slope={slope:.4f})')

    plt.title('Miss Distance vs Velocity of Asteroids')
    plt.xlabel('Miss Distance (kilometers)')
    plt.ylabel('Velocity (miles per hour)')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()

    plt.show()



# Load and preprocess the data
name = "nasa.csv"
df = load_data(name)

# Mask and clean data
df = mask_data(df)

# Run all functions and display results
print("data_details:\n", data_details(df), "\n")

print("max_absolute_magnitude:\n", max_absolute_magnitude(df), "\n")

print("closest_to_earth:\n", closest_to_earth(df), "\n")

print("common_orbit:\n", common_orbit(df), "\n")

print("min_max_diameter:\n", min_max_diameter(df), "\n")

# Run all plots
plt_hist_diameter(df)
plt_hist_common_orbit(df)
plt_pie_hazard(df)
plt_linear_motion_magnitude(df)


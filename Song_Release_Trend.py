import pandas as pd
import matplotlib.pyplot as plt

# Student info
student_name = "Marv Inocencio"
student_id = "20250351"

# File path
csv_file = r"C:\Users\lenovo\Lab7_Data_Visualization_Inocencio\spotify_dataset\spotify_top_1000_tracks.csv"

# Colors
color_bar = "mediumspringgreen"
color_line = "royalblue"

try:
    # Load data
    df = pd.read_csv(csv_file)

    # 🔥 prevent freezing
    df = df.sample(n=min(500, len(df)), random_state=42)

    # Ensure year exists
    df['release_year'] = pd.to_datetime(df['release_date'], errors='coerce').dt.year

    # Drop invalid years
    df = df.dropna(subset=['release_year'])

    # Group by year
    yearly_counts = df['release_year'].value_counts().sort_index()

    # Cumulative sum
    cumulative = yearly_counts.cumsum()

    # Plot
    plt.figure(figsize=(12, 6))

    # Bar = yearly
    plt.bar(
        yearly_counts.index,
        yearly_counts.values,
        color=color_bar,
        alpha=0.6,
        label="Yearly Releases"
    )

    # Line = cumulative
    plt.plot(
        cumulative.index,
        cumulative.values,
        color=color_line,
        marker='o',
        label="Cumulative Growth"
    )

    plt.title(f"Song Release Trend\n{student_name} ({student_id})")
    plt.xlabel("Year")
    plt.ylabel("Number of Songs")

    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.4)

    plt.show()

except FileNotFoundError:
    print(f"Error: File not found → {csv_file}")
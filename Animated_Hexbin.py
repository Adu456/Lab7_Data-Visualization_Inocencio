import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

# Student info
student_name = "Marv Inocencio"
student_id = "2025-0351"
cmap_color = 'viridis' # Pwede mong palitan ng 'magma' o 'plasma'

# File path (Relative path is safer kung nasa iisang folder kayo)
csv_file = r"C:\Users\lenovo\Lab7_Data_Visualization_Inocencio\spotify_dataset\spotify_top_1000_tracks.csv"

try:
    # 1. Load data
    df = pd.read_csv(csv_file)

    # 2. Pre-processing
    # I-check natin kung 'year' or 'release_date' ang gamit sa CSV mo
    if 'year' not in df.columns and 'release_date' in df.columns:
        df['year'] = pd.to_datetime(df['release_date'], errors='coerce').dt.year
    
    df = df.dropna(subset=['year', 'duration_min', 'popularity'])

    # 3. Get Limits (Para hindi "tatalon" ang graph)
    x_min, x_max = df['duration_min'].min(), df['duration_min'].max()
    y_min, y_max = df['popularity'].min(), df['popularity'].max()

    # Kunin natin lahat ng years pero i-sample natin para mabilis (e.g., every 5 years)
    all_years = sorted(df['year'].unique())
    # Kung masyadong madami, kunin lang natin ang last 15 steps para mabilis i-save
    years_to_plot = all_years[-15:] 

    # 4. Figure setup
    fig, ax = plt.subplots(figsize=(10, 7))

    def update(i):
        ax.clear()
        current_year = years_to_plot[i]
        
        # CUMULATIVE: Lahat ng kanta hanggang sa year na ito
        data = df[df['year'] <= current_year]

        # Hexbin calculation
        # 'extent' ang secret para hindi gumagalaw ang axis
        hb = ax.hexbin(
            data['duration_min'], 
            data['popularity'], 
            gridsize=20, 
            cmap=cmap_color, 
            mincnt=1,
            extent=[x_min, x_max, y_min, y_max] 
        )

        ax.set_title(f"Density Map: Duration vs Popularity\nStudent: {student_name} ({student_id}) | Year: <= {int(current_year)}")
        ax.set_xlabel("Duration (min)")
        ax.set_ylabel("Popularity Score")
        
        return hb,

    # 5. Animation (PillowWriter for GIF)
    print("Generating animation... wait lang bro, wag mong i-close.")
    ani = FuncAnimation(fig, update, frames=len(years_to_plot), interval=500)

    # Save GIF
    output_filename = "density_animation.gif"
    ani.save(output_filename, writer=PillowWriter(fps=2))

    plt.close()
    print(f"Success! Saved as: {output_filename}")

except FileNotFoundError:
    print(f"Error: Hindi ko mahanap yung CSV sa path na: {csv_file}")
except Exception as e:
    print(f"May error na lumabas: {e}")
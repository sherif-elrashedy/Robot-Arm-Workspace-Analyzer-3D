import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def modern_robot_analyzer():
    print(" Modern Robot Workspace Pro-Analyzer ---")
    
    # 1. Inputs
    try:
        num_links = int(input("Enter number of Links: "))
        lengths = [float(input(f"  > Length of Link {i+1} (in meters): ")) for i in range(num_links)]
        samples = 10000 
    except ValueError:
        print("[Error] Please enter valid numbers.")
        return

    # 2. Geometric Calculations
    max_reach = sum(lengths)
    longest_link = max(lengths)
    min_reach = max(0, longest_link - (max_reach - longest_link))
    
    # Dexterous Zone Calculation
    if num_links > 1:
        dex_radius = max(0, sum(lengths[:-1]) - lengths[-1])
    else:
        dex_radius = 0

    # Volume Calculations (m³)
    reachable_vol = (4/3) * np.pi * (max_reach**3 - min_reach**3)
    dexterous_vol = (4/3) * np.pi * (dex_radius**3 - min_reach**3)

    # 3. Points Generation (Monte Carlo)
    x_pts, y_pts, z_pts = [], [], []
    for _ in range(samples):
        tx, ty, tz = 0, 0, 0
        for l in lengths:
            theta = np.random.uniform(0, 2 * np.pi)
            phi = np.random.uniform(0, np.pi)
            tx += l * np.sin(phi) * np.cos(theta)
            ty += l * np.sin(phi) * np.sin(theta)
            tz += l * np.cos(phi)
        x_pts.append(tx)
        y_pts.append(ty)
        z_pts.append(tz)

    # 4. Visualization Setup (Modern White Theme)
    plt.style.use('seaborn-v0_8-whitegrid') # ثيم عصري نظيف
    fig = plt.figure(figsize=(14, 10), facecolor='white')
    ax = fig.add_subplot(111, projection='3d')
    ax.set_facecolor('white')

    # Color Mapping - Using 'viridis' for a professional look
    dist = np.sqrt(np.array(x_pts)**2 + np.array(y_pts)**2 + np.array(z_pts)**2)
    scatter = ax.scatter(x_pts, y_pts, z_pts, c=dist, cmap='viridis', alpha=0.1, s=2)

    # 5. Drawing X, Y, Z Axes (RGB Convention)
    axlen = max_reach * 1.2
    # X - Red
    ax.quiver(0, 0, 0, axlen, 0, 0, color='#FF3B30', lw=3, arrow_length_ratio=0.05)
    ax.text(axlen, 0, 0, "X", color='#FF3B30', fontweight='bold')
    # Y - Green
    ax.quiver(0, 0, 0, 0, axlen, 0, color='#34C759', lw=3, arrow_length_ratio=0.05)
    ax.text(0, axlen, 0, "Y", color='#34C759', fontweight='bold')
    # Z - Blue
    ax.quiver(0, 0, 0, 0, 0, axlen, color='#007AFF', lw=3, arrow_length_ratio=0.05)
    ax.text(0, 0, axlen, "Z", color='#007AFF', fontweight='bold')

    # 6. Robot Model Rendering (Modern Industrial Colors)
    curr = np.array([0, 0, 0])
    for i in range(num_links):
        # Sample pose
        next_p = curr + np.array([lengths[i]*0.5, lengths[i]*0.2, lengths[i]*0.7])
        # Link (Slate Gray)
        ax.plot([curr[0], next_p[0]], [curr[1], next_p[1]], [curr[2], next_p[2]], 
                color='#1C1C1E', lw=7, solid_capstyle='round', zorder=10)
        # Joint (Electric Blue)
        ax.scatter(curr[0], curr[1], curr[2], color='#5856D6', s=120, edgecolors='white', zorder=11)
        curr = next_p
    # Gripper
    ax.scatter(curr[0], curr[1], curr[2], color='#FF9500', marker='D', s=180, label='Gripper')

    # 7. Professional Sidebar (Clean White Box)
    info_text = (
        f" WORKSPACE ANALYSIS\n"
        f"━━━━━━━━━━━━━━━\n"
        f"● Links: {num_links}\n"
        f"● Max Reach: {max_reach:.2f} m\n\n"
        f"VOLUME DATA\n"
        f"Reachable: {reachable_vol:.3f} m³\n"
        f"Dexterous: {dexterous_vol:.3f} m³\n\n"
        f" COLOR GUIDE\n"
        f"Yellow: High Reach Area\n"
        f"Purple: Base Core Area"
    )
    plt.figtext(0.05, 0.25, info_text, color='#1C1C1E', fontsize=11, family='monospace',
                bbox=dict(facecolor='#F2F2F7', alpha=0.9, edgecolor='#AEAEB2', boxstyle='round,pad=1.5'))

    # 8. Colorbar & Limits
    cbar = fig.colorbar(scatter, ax=ax, shrink=0.5, aspect=15, pad=0.1)
    cbar.set_label('Reach Intensity (Distance)', color='#1C1C1E')

    ax.set_xlim([-max_reach, max_reach])
    ax.set_ylim([-max_reach, max_reach])
    ax.set_zlim([-max_reach, max_reach])
    
    # Styling Grid
    ax.grid(True, linestyle='--', alpha=0.4)
    ax.set_title(f"3D Robot System Visualization\nTotal Vol: {reachable_vol:.2f} m³", 
                 color='#1C1C1E', fontsize=16, fontweight='bold', pad=20)

    print("\n[Controls] Drag Left-Click to Orbit | Scroll to Zoom.")
    plt.show()

if __name__ == "__main__":
    modern_robot_analyzer()
    
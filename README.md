# 🦾 3D Robot Arm Workspace Analyzer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![Engineering](https://img.shields.io/badge/Mechatronics-Senior_2026-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

An advanced, high-performance **3D Robotic Manipulator Simulator** designed to calculate and visualize the **Reachable** and **Dexterous** workspaces for any N-Link robot arm. Built with Python for engineers who need a lightweight yet powerful alternative to heavy software like MATLAB.

---

## 🚀 Key Features

* **Multi-DOF Support:** Analyze any number of links and degrees of freedom dynamically.
* **Volumetric Analysis:** Automatically calculates the working volume in cubic meters ($m^3$).
* **High-Contrast Spectral Mapping:** Uses vivid color gradients to represent reach intensity and distance from the base.
* **Interactive 3D Graphics:** Full manual control over Orbit, Pan, and Zoom for detailed inspection.
* **Industrial Components:** Renders a realistic mechanical base, joints, and a Tool Center Point (TCP).

---

## 🧠 The Engineering Logic

### 1. Forward Kinematics
The simulator uses the standard Forward Kinematics model to transform joint angles into Cartesian space.


### 2. Monte Carlo Simulation
Instead of solving complex analytical boundary equations, this tool utilizes the **Monte Carlo method** to generate thousands of random joint configurations, creating a dense "Point Cloud" that accurately represents the physical limits of the arm.

---

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YourUsername/Robot-Arm-Workspace-Analyzer-3D.git
   cd Robot-Arm-Workspace-Analyzer-3D
   ```

2. **Install dependencies:**
   ```bash
   pip install numpy matplotlib
   ```

3. **Run the analyzer:**
   ```bash
   python main.py
   ```

---

## 📈 System Output Analysis

The dashboard provides real-time feedback on:
* **Reachable Volume:** Total space the end-effector can touch.
* **Dexterous Volume:** The "High-Performance" zone where the robot maintains maximum maneuverability.
* **Internal Voids:** Identifies "dead zones" where the arm cannot reach due to link geometry.

---

## 👨‍🔬 Author

**Sherif El-Rashidy**
* *Mechatronics Engineering
* [LinkedIn](www.linkedin.com/in/sherifel-rashedy)

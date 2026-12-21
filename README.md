<p align="center">
  <img src="assets/banner.png" alt="Ceramic Capacitor Lab — 3D Electrostatic Simulation & Dielectric Analysis" width="100%">
</p>

<h1 align="center">⚡ Ceramic Capacitor Lab</h1>

<h3 align="center">Interactive 3D Electrostatic Simulation & Dielectric Analysis</h3>

<p align="center">
  <strong>A computational electromagnetics project built with Python.</strong>
  <br>
  Numerical field simulation, dielectric behavior analysis, and interactive 3D visualization of ceramic disc capacitors.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/NumPy-Scientific%20Computing-013243?style=for-the-badge&logo=numpy" alt="NumPy">
  <img src="https://img.shields.io/badge/SciPy-Numerical%20Methods-8CAAE6?style=for-the-badge&logo=scipy" alt="SciPy">
  <img src="https://img.shields.io/badge/PyVista-3D%20Visualization-00A98F?style=for-the-badge" alt="PyVista">
  <img src="https://img.shields.io/badge/PyQt5-Desktop%20GUI-41CD52?style=for-the-badge&logo=qt" alt="Qt">
</p>

---

## 📖 Overview

**Ceramic Capacitor Lab** is an interactive scientific simulation application designed to investigate the electrostatic behavior of ceramic disc capacitors.

The application numerically solves the axisymmetric electrostatic potential equation using a finite-volume formulation and visualizes the resulting electric field, equipotential contours, surface charges, and dielectric polarization in both 2D and 3D.

Users can modify the capacitor geometry, dielectric material, applied voltage, and temperature to explore how these parameters influence capacitance and other electrical characteristics.

The project combines numerical computation with interactive scientific visualization to make complex electromagnetic phenomena easier to understand and investigate.

## 🖼️ Screenshots & Demo

### Main simulation interface

<p align="center">
  <img src="capacitor_result.png" alt="Ceramic Capacitor Lab main simulation result" width="100%">
</p>

### 3D capacitor visualization

<p align="center">
  <img src="assets/screenshots/001.png" alt="3D ceramic capacitor model with component labels and electric field lines" width="100%">
</p>

### Exploded physics view

<p align="center">
  <img src="assets/screenshots/002.png" alt="Exploded capacitor view showing electrodes, dielectric polarization and charge distribution" width="100%">
</p>

### Charging animation

<p align="center">
  <img src="assets/animations/charge.gif" alt="Animated capacitor charging demonstration" width="75%">
</p>

## ✨ Features

### 🔬 Numerical Electromagnetic Simulation

- Axisymmetric finite-volume formulation.
- Numerical solution of the electrostatic potential distribution.
- Spatially varying dielectric permittivity.
- Electric field calculation and visualization.
- Equipotential contours and electric flux lines.
- Edge fringing field analysis.

### 🧪 Dielectric Material Analysis

Explore four dielectric configurations:

| Material | Relative Permittivity (εr) |
|:---|---:|
| Air (Test) | 1 |
| C0G (Class 1) | 60 |
| X7R (Class 2) | 3000 |
| Y5V (Class 2) | 10000 |

The simulation includes illustrative temperature and DC-bias-dependent permittivity models to demonstrate dielectric behavior.

### 🖥️ Interactive 3D Visualization

- 3D ceramic capacitor geometry.
- Ceramic dielectric and electrode representation.
- Protective coating visualization.
- Positive and negative charge distribution.
- Bound charges and dielectric polarization.
- Electric field lines.
- Exploded physics visualization.
- Cut-away view and component labels.

### 📊 Electrical Parameter Analysis

The application calculates and displays:

- Simulated capacitance.
- Ideal parallel-plate capacitance.
- Stored electric charge.
- Stored electrostatic energy.
- Electric field intensity.
- Electric flux density.
- Dielectric polarization.
- Effective relative permittivity.
- Capacitance variation.
- Electrode surface area.
- Fringing-field contribution.
- Energy density.
- Dielectric breakdown margin.
- RC charging time constant.
- Kirchhoff approximation comparison for the air configuration.

### ⚙️ Interactive Controls

- Adjustable disc diameter.
- Adjustable dielectric thickness.
- Material selection.
- Applied voltage adjustment.
- Temperature adjustment.
- Real-time parameter updates.
- Animated capacitor charging.
- Reset to default configuration.
- PNG screenshot export.

## 🧠 Mathematical Model

The simulation is based on the axisymmetric electrostatic equation:

$$
\nabla \cdot (\varepsilon \nabla V) = 0
$$

Assuming rotational symmetry, the equation in cylindrical coordinates \((r,z)\) becomes:

$$
\frac{1}{r}\frac{\partial}{\partial r}
\left(r\varepsilon\frac{\partial V}{\partial r}\right)
+
\frac{\partial}{\partial z}
\left(\varepsilon\frac{\partial V}{\partial z}\right)
= 0
$$

Where:

- \(V\): Electric potential.
- \(\varepsilon\): Spatially dependent permittivity.
- \(r\): Radial coordinate.
- \(z\): Axial coordinate.

The numerical formulation uses a non-uniform mesh and a sparse matrix representation. The resulting linear system is solved using SciPy's sparse linear solver.

### Electric Field

The electric field is obtained from the negative gradient of the electric potential:

$$
\vec{E} = -\nabla V
$$

### Capacitance

Capacitance is calculated using the electrostatic energy method:

$$
C = \frac{2W_e}{(\Delta V)^2}
$$

### Charge and Stored Energy

The stored electric charge is calculated using:

$$
Q = C\Delta V
$$

The stored electrostatic energy is:

$$
W_e = \frac{1}{2}C(\Delta V)^2
$$

### RC Charging Time Constant

The RC charging time constant is calculated as:

$$
\tau = RC
$$

Where:

- \(R\): Circuit resistance.
- \(C\): Capacitance.
- \(\tau\): RC time constant.

## 🛠️ Technology Stack

| Technology | Purpose |
|:---|:---|
| Python | Core application and numerical implementation |
| NumPy | Numerical arrays and mathematical operations |
| SciPy | Sparse matrix construction and linear solving |
| PyVista | 3D scientific visualization |
| PyVistaQt | Qt-integrated 3D rendering |
| QtPy / PyQt5 | Desktop graphical interface |
| Pillow | Image processing and custom graphical elements |

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/amirarzni/ceramic-capacitor-lab.git
cd ceramic-capacitor-lab
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```bat
venv\Scripts\activate.bat
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python ceramic_capacitor.py
```

## 🎮 How to Use

1. Launch the application.
2. Adjust the capacitor diameter and dielectric thickness.
3. Select a dielectric material.
4. Set the applied voltage and temperature.
5. Explore the 3D capacitor model and 2D electrostatic cross-section.
6. Enable or disable electric field lines and component labels.
7. Switch to the exploded physics view to investigate dielectric polarization.
8. Use **ANIMATE CHARGING** to visualize the charging process.
9. Export your simulation results as a PNG screenshot.

## 📐 Numerical Validation

The application includes an additional air-only simulation and compares its calculated capacitance with the Kirchhoff approximation for thin circular parallel plates.

This provides a useful numerical reference for examining the influence of edge fringing fields.

## ⚠️ Scientific Notes & Limitations

This project is an educational and computational demonstration.

- Material permittivity and temperature-dependent behavior are illustrative approximations, not guaranteed manufacturer-specific datasheet models.
- Breakdown strengths are typical illustrative values.
- The model assumes an axisymmetric geometry.
- The charging animation illustrates an RC-like charging curve; it is not a full transient electromagnetic simulation.
- Charge-symbol counts and some visualization elements are illustrative. Numerical values in the results table are calculated from the implemented model.
- Numerical accuracy depends on mesh resolution, boundary conditions, and material assumptions.

## 📁 Project Structure

```text
ceramic-capacitor-lab/
├── .gitignore
├── capacitor_result.png
├── ceramic_capacitor.py
├── LICENSE
├── README.md
├── requirements.txt
└── assets/
    ├── banner.png
    ├── animations/
    │   └── charge.gif
    └── screenshots/
        ├── 001.png
        └── 002.png
```

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## 🎓 Academic Background

Developed as an academic computational electromagnetics project at **Sahand University of Technology**.

**Author:** Amir Arzani  
**Website:** [amirarzani.ir](https://amirarzani.ir)

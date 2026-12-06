# TubeLab — Parametric 3D Tubular Modelling

TubeLab is an interactive web application for constructing, visualizing and analyzing hollow three-dimensional tubular geometries using Ball Bézier curves, circular sweep and sphere-envelope methods.

Developed as an academic project for the Geometric Modelling II course at the University of Debrecen.

## Live Application

[Launch TubeLab](https://tubelab-yusif.streamlit.app/)

## Key Features

- Interactive 3D tubular geometry generation.
- Parametric control of four control balls.
- Circular sweep and sphere-envelope construction methods.
- Adjustable wall thickness and mesh resolution.
- Parallel transport frames for stable surface construction.
- Interactive Bézier curve and Bernstein basis visualization.
- Numerical analysis of curvature, surface area, volume and curve length.
- OBJ mesh and CSV data export.
- Integrated academic presentation.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Mathematical algorithms and application logic |
| NumPy | Numerical computations |
| Streamlit | Interactive web interface |
| Plotly | Interactive 3D visualization |
| Git & GitHub | Version control and source code management |
| Streamlit Community Cloud | Cloud hosting and automated deployment |

## Local Installation

Clone the repository:

```bash
git clone https://github.com/yusif679/GeometricModelling_TubeLab.git
cd GeometricModelling_TubeLab/TubeLabPython
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch the application:

```bash
python -m streamlit run app.py
```

## Project Documentation

- [Technical Documentation](TubeLabPython/README.md)
- [Development Task Tracker](TubeLabPython/TASKS.md)
- [AI Contribution Statement](TubeLabPython/AI_CONTRIBUTION.md)
- [Mathematical Implementation](TubeLabPython/geometry.py)
- [Automated Tests](TubeLabPython/test_geometry.py)

## Deployment

The application is hosted on Streamlit Community Cloud and connected directly to this GitHub repository. Source code updates pushed to the deployment branch are automatically reflected in the hosted application.

## Academic Information

- **Author:** Yusif Mammadov
- **Institution:** University of Debrecen
- **Faculty:** Faculty of Informatics
- **Course:** Geometric Modelling II
- **Year:** 2026
- **Development approach:** AI-assisted development

---

Developed for educational purposes, combining computational geometry, mathematical modelling and interactive web technologies.

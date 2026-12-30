# ConeFlow | AI-Powered Industrial Packaging Simulator

An interactive desktop application that combines Machine Learning,
Industrial Automation and Robotics to simulate and optimise yarn
cone packaging operations.

## Application Preview

![ConeFlow Packaging Simulator](dashboard.png)

### Sample Simulation Results

| Parameter | Result |
|---|---|
| Cones per Carton | 24 |
| Total Cartons | 100 |
| Total Cones | 2,400 |
| Packaging Configurations Evaluated | 9 |
| Optimisation Objective | Lowest Cost |
| Predicted Cycle Time | 85.3 seconds |
| Estimated Cost per Carton | ₹49.64 |
| Total Production Time | 142.2 minutes |
| Total Estimated Cost | ₹4,964 |

*Results are generated using synthetic data for demonstration purposes.*

## Project Overview

Inspired by my industrial internship at Sintex Yarns, a member of
Reliance Industries, ConeFlow explores how machine learning and
automated decision-making can support industrial packaging operations.

The application evaluates packaging configurations, predicts cycle
times and estimates production costs through a visual simulation.

## Key Features

- Machine learning-based cycle time prediction
- Automated packaging configuration selection
- Robotic pick-and-place simulation
- Vacuum-assisted separator placement simulation
- Production time and cost estimation
- Interactive desktop dashboard
- Cost and cycle time optimisation
- Animated packaging workflow

## Technology Stack

| Technology | Application |
|---|---|
| Python | Core programming |
| Scikit-learn | Machine learning |
| Random Forest Regressor | Cycle time prediction |
| NumPy | Numerical computations |
| CustomTkinter | Desktop interface |
| Unittest | Automated testing |

## System Workflow

```mermaid
flowchart TD
    A[Production Requirements] --> B[Configuration Filtering]
    B --> C[ML Cycle Time Prediction]
    C --> D[Cost and Time Evaluation]
    D --> E[Configuration Selection]
    E --> F[Robotic Packaging Simulation]
    F --> G[Production Estimates]
```

## Machine Learning Approach

ConeFlow uses a Random Forest Regressor trained on synthetic
operational data to estimate packaging cycle times.

The system evaluates compatible configurations and ranks them
according to two optimisation objectives:

- Lowest Cost
- Shortest Cycle Time

## Industrial Automation Concepts

- Robotic material handling
- Pick-and-place mechanisms
- Vacuum-based actuation
- Automated packaging sequences
- Production planning
- Industrial decision support

## Installation

Clone the repository.

```bash
git clone https://github.com/rahakaustav-create/ConeFlow.git
cd ConeFlow
```

Create and activate a virtual environment on macOS.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies.

```bash
python -m pip install -r requirements.txt
```

Launch the application.

```bash
python main.py
```

## Testing

Run automated tests using the following command.

```bash
python -m unittest -v
```

## Limitations

This is an independent educational simulation developed using
synthetic data and assumed operational parameters.

The application does not control physical machinery or use
confidential industrial production data. Predictions and cost
estimates have not been validated against factory operations.

## Future Scope

- Integration with industrial sensors
- Real-time production monitoring
- Computer vision-based quality inspection
- AI-based predictive maintenance
- Physical robotic system integration

## Author

**Kaustav Raha**

Artificial Intelligence and Robotics  
Thapar Institute of Engineering & Technology

[LinkedIn](https://www.linkedin.com/in/kaustav-raha-525102380/)
| [GitHub](https://github.com/rahakaustav-create)

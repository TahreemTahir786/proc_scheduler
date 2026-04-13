# Multi-Resource Scheduling Optimisation Simulator 

This project implements a generic diagnostic-lab scheduling simulator designed to model high-complexity workflows involving multiple constrained resources, including skilled human operators, machine compatibility, job urgency, processing times, and ingredient availability. The simulator was built as a proof-of-concept for a scheduling optimisation role focused on replacing inefficient FIFO-style operational sequencing with more intelligent heuristic scheduling.

like single-server queue demonstrations, this simulator models the scheduling problem as a constrained multi-resource assignment problem. At each decision epoch, feasible job-pharmacist-machine triplets are enumerated and scored, and a conflict-free assignment set is selected, enabling realistic parallel scheduling.


## Features

- **Job Generation:** Simulates jobs with varying urgency, requirements, and deadlines.
- **Resource Modeling:** Pharmacists, machines, and inventory batches with realistic constraints.
- **Scheduling Policies:** FIFO, SJF, EDF, Matching, and EMLP (ML-based) policies.
- **Simulation Engine:** Runs experiments and collects performance metrics.
- **Reporting & Visualization:** Summarizes results and generates comparative plots.

## Project Structure

```
app/
  config.py           # Simulation configuration
  main.py             # Entry point for running simulations
  domain/             # Core entities and metrics
  policies/           # Scheduling and matching policies
  reporting/          # Result summarization and plotting
  services/           # Feasibility and matching logic
  simulation/         # Job/resource generators and simulator
docker-compose.yaml   # Docker Compose setup
Dockerfile            # Container build instructions
requirements.txt      # Python dependencies
```

## Getting Started

### Prerequisites

- Docker (recommended) or Python 3.11+
- (If running locally) Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```

### Running with Docker

1. **Build and start the simulation:**
	```bash
	docker compose up --build
	```
2. The simulation will run and print results to the console, including summary tables and plots.

### Running Locally

1. Install dependencies:
	```bash
	pip install -r requirements.txt
	```
2. Run the simulation:
	```bash
	python -m app.main
	```

## Policies Implemented

The following scheduling and matching policies are implemented and compared:

### FIFO (First-In-First-Out)
Jobs are scheduled in the order they arrive (by release time). This simple policy does not consider job urgency or processing time.

**Scoring:** Lower release time is prioritized.

### SJF (Shortest Job First)
Prioritizes jobs with the shortest processing time, aiming to minimize average flow time.

**Scoring:** Lower process time is prioritized.

### EDF (Earliest Due Date First)
Selects jobs with the earliest due date, focusing on minimizing lateness and tardiness.

**Scoring:** Lower due time is prioritized.

### Matching Policy
A heuristic-based policy that considers multiple factors:
- Job priority weight (urgency)
- Slack (time until due date minus processing time)
- Job age (how long it has been waiting)
- Pharmacist skill match
- Machine type match

**Scoring:** Combines the above factors into a weighted score to select the best job-pharmacist-machine triplets.

### EMLP_MATCHING (Ensemble MLP Matching)
An advanced policy using an ensemble of Multi-Layer Perceptron (MLP) regressors to predict the best job-pharmacist-machine assignments. The model is trained on synthetic data generated from the job/resource pool and uses features such as priority, slack, age, skill match, and machine match.

**Scoring:** The average prediction from the ensemble is used to rank assignments.

---

## Output

- **Tabular summary** of key metrics (flow time, tardiness, utilization, etc.)
- **Bar plots** comparing policy performance

## Customization

- Adjust simulation parameters in `app/config.py`
- Add or modify policies in `app/policies/`
- Extend reporting in `app/reporting/`

## Development & Testing

- Source code is modular and organized by domain.
- Add tests in the `tests/` directory (pytest recommended).

## Future Integrations & Upgrades

The following enhancements are planned to further improve the simulation framework:

### 1. Monte Carlo Experiment Runner
Currently, the simulation runs with a single random seed. To ensure robust and credible evaluation, a future upgrade will:
- Run simulations across multiple seeds (e.g., 42–61)
- Aggregate and average metrics across replications

**Benefit:** Multiple replications provide statistically meaningful results and more reliable policy comparisons.

### 2. Ingredient Scarcity Pressure
At present, ingredients are always abundant. Planned improvements include:
- Lowering the quantity for some ingredient batches
- Shortening expiry times for some batches

**Benefit:** Scarcity introduces realistic constraints, making the scheduling problem more challenging and meaningful.

### 3. Setup/Changeover Penalty
Machines will track the family of jobs they last processed. If a new job's family differs, a setup penalty (time or cost) will be applied.

**Benefit:** This models real-world changeover costs and encourages batching, making heuristics and ML policies more sophisticated.

### 4. Scheduler API Integration
To support integration with external or proprietary systems, a REST API will be added with endpoints such as:
- `POST /run-simulation`
- `POST /schedule-once`
- `GET /health`

**Benefit:** Enables programmatic access and integration with other software platforms.

---

## Author
Tahreem Tahir.

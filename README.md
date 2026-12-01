# Personal Cybersecurity Hygiene & Risk Modeling Study

Supporting code, synthetic behavioral datasets, and Monte Carlo simulation scripts for the research paper:
**"Implementing Cybersecurity Methodologies in Everyday Life: A Quantitative Behavioral & Risk Assessment"**

## Repository Structure
- `README.md` — Project overview, methodology summary, and reproduction steps.
- `requirements.txt` — Python dependencies required to run the analysis.
- `data/baseline_survey_parameters.csv` — Input parameters for baseline, moderate, and full-implementation scenarios.
- `data/simulated_cohort_measurements.csv` — De-identified / synthetic dataset ($N = 500$ simulated household profiles) matching the paper's empirical parameters.
- `src/simulate_risk.py` — Monte Carlo risk-reduction & cost-benefit (NPV / annualized loss expectancy) model.
- `results/summary_metrics.csv` — Generated output table matching Section 3 of the manuscript.

## Reproduction Instructions
1. Clone this repository and navigate into the directory:
   ```bash
   git clone https://github.com/<your-username>/personal-cybersecurity-study.git
   cd personal-cybersecurity-study
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the simulation and generate result tables:
   ```bash
   python src/simulate_risk.py
   ```
4. Verify that `results/summary_metrics.csv` matches the scenario values reported in the paper.

## License & Ethics
All individual records in `data/` are synthetically generated using published behavioral baselines (NIST, ENISA, Verizon DBIR) to guarantee zero exposure of personally identifiable information (PII).

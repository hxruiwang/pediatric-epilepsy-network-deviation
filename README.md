# epi-netdev

Code template for the study:

**Individualized Multimodal Network Deviations Predict Seizure and Cognitive Outcomes in Pediatric Epilepsy**

This repository provides a clean, shareable implementation framework for multimodal pediatric epilepsy network-deviation analysis. It is intended for manuscript code release and reproducible analysis documentation. Patient-level imaging and clinical data are not included.

## Overview

The pipeline supports:

- Developmentally normalized network-deviation estimation
- Multimodal feature integration across structural, functional, morphometric, dynamic, and controllability measures
- Network subtype discovery
- Outcome prediction for seizure freedom, drug-resistant epilepsy, and cognitive decline
- Longitudinal network-remodeling analysis

## Repository Structure

```text
epi-netdev/
├── config/                 # YAML configuration files
├── dataset/                # Dataset loading utilities and data documentation
├── epinetdev/              # Core analysis package
├── models/                 # Predictive models and clustering modules
├── utils/                  # Shared utilities
├── scripts/                # Command-line entry points
├── results/                # Output directory, ignored except for placeholder
├── notebooks/              # Optional exploratory notebooks
├── analysis.py             # End-to-end analysis entry point
├── requirements.txt        # Python dependencies
└── README.md
```

## Data Availability

The original patient-level clinical, MRI, EEG, and neuropsychological data are not distributed in this repository because of privacy and ethical restrictions. Users may run the code with their own data after formatting it according to `dataset/DATA_FORMAT.md`.

Expected input tables include:

- `clinical.csv`
- `outcomes.csv`
- `network_features.csv`
- `longitudinal_features.csv`, optional

## Quick Start

```bash
git clone https://github.com/<your-user>/epi-netdev.git
cd epi-netdev
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python analysis.py --config config/default.yaml
```

## Example Commands

Estimate individualized deviation scores:

```bash
python scripts/run_deviation.py --config config/default.yaml
```

Train outcome-prediction models:

```bash
python scripts/train_predictors.py --config config/default.yaml
```

Run subtype discovery:

```bash
python scripts/run_subtyping.py --config config/default.yaml
```

Analyze longitudinal remodeling:

```bash
python scripts/run_longitudinal.py --config config/default.yaml
```

## Citation

If you use this code, please cite the associated manuscript:

Rui Wang. *Individualized Multimodal Network Deviations Predict Seizure and Cognitive Outcomes in Pediatric Epilepsy.*

## License

This project is released under the MIT License.

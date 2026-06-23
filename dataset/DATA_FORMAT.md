# Data Format

This repository does not contain patient-level data. To run the pipeline, prepare de-identified CSV files with one row per participant.

## `clinical.csv`

Required columns:

| Column | Description |
|---|---|
| `subject_id` | De-identified subject identifier |
| `age` | Age at baseline MRI |
| `sex` | Sex coded consistently, for example `0/1` or `F/M` |
| `seizure_frequency` | Baseline monthly seizure frequency |
| `eeg_severity` | Baseline EEG discharge burden or severity score |
| `mri_negative` | MRI-negative status |
| `baseline_fsiq` | Baseline Full-Scale IQ |

## `network_features.csv`

Required columns:

| Column | Description |
|---|---|
| `subject_id` | De-identified subject identifier |
| `sc_*` | Structural-connectivity features |
| `fc_*` | Functional-connectivity features |
| `ms_*` | Morphometric-similarity features |
| `dyn_*` | Dynamic functional-state features |
| `ctrl_*` | Network controllability features |

## `outcomes.csv`

Required columns:

| Column | Description |
|---|---|
| `subject_id` | De-identified subject identifier |
| `seizure_free_12m` | 12-month sustained seizure freedom |
| `dre_12m` | Drug-resistant epilepsy at 12 months |
| `cognitive_decline_12m` | Cognitive decline at 12 months |
| `delta_fsiq_12m` | 12-month Full-Scale IQ change |

## Optional `longitudinal_features.csv`

Use this file for baseline-to-follow-up changes:

| Column | Description |
|---|---|
| `subject_id` | De-identified subject identifier |
| `delta_fc_deviation` | Change in functional-connectivity deviation |
| `delta_multimodal_deviation` | Change in multimodal deviation |
| `delta_average_controllability` | Change in average controllability |
| `delta_abnormal_state_occupancy` | Change in abnormal dynamic-state occupancy |

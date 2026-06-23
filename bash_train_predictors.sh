#!/usr/bin/env bash
set -euo pipefail

python scripts/train_predictors.py --config config/default.yaml

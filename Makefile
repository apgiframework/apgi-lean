# APGI Verification System — Makefile
# Machine-checked consistency proofs and numerical tests for the APGI specification.
#
# Usage:
#   make build              — build Lean (lake build --wfail)
#   make cache              — fetch Lean cache
#   make python-install     — set up Python venv and dependencies
#   make python-check       — run Python consistency checks
#   make test               — run full Python test suite
#   make verify             — full verification (Lean + Python)
#   make clean              — remove build artifacts and cache
#   make clean-all          — clean + remove venv and outputs

PYTHON      ?= python3
VENV_DIR     = .venv
VENV_BIN     = $(VENV_DIR)/bin
PYTHON_VENV  = $(VENV_BIN)/python
PIP          = $(VENV_BIN)/pip
LAKE         = lake
OUTPUT_DIR   = verification/reports

.PHONY: help build cache python-install python-check test reports verify clean clean-all

## Default target
help:
	@echo "APGI Verification System"
	@echo "======================="
	@echo ""
	@echo "Lean targets:"
	@echo "  make cache              fetch Lean/Mathlib cache"
	@echo "  make build              build Lean proofs"
	@echo ""
	@echo "Python targets:"
	@echo "  make python-install     set up Python venv"
	@echo "  make python-check       run consistency checks"
	@echo "  make test               run full test suite"
	@echo "  make reports            regenerate committed verification reports"
	@echo ""
	@echo "Combined:"
	@echo "  make verify             full verification"
	@echo ""
	@echo "Cleanup:"
	@echo "  make clean              remove build artifacts"
	@echo "  make clean-all          clean + venv + outputs"

## Lean build targets
cache:
	$(LAKE) exe cache get

build: cache
	$(LAKE) build --wfail

## Python setup
python-install:
	$(PYTHON) -m venv $(VENV_DIR)
	$(PIP) install --upgrade pip setuptools wheel
	$(PIP) install -r verification/python/requirements.txt

## Python verification steps (require venv)
python-check: $(VENV_DIR)
	$(PYTHON_VENV) verification/python/generate_lean.py --check
	$(PYTHON_VENV) verification/python/check_consistency.py

test: $(VENV_DIR)
	$(PYTHON_VENV) -m pytest -q verification/python

## Regenerate the committed reports (test_report_freshness.py fails when they are stale).
## The CI-reproducibility pilot criterion is met only by the copy CI generates.
reports: $(VENV_DIR)
	$(PYTHON_VENV) verification/python/generate_lean.py
	$(PYTHON_VENV) verification/python/make_traceability.py
	$(LAKE) build --wfail
	cd verification/python && ../../$(PYTHON_VENV) make_release_manifest.py
	$(PYTHON_VENV) verification/python/make_report.py --lean-ok
	cd verification/python && ../../$(PYTHON_VENV) -m pytest -q -p no:cacheprovider --junitxml=../reports/junit.xml || true
	$(PYTHON_VENV) verification/python/make_report.py --junit verification/reports/junit.xml --lean-ok

## Combined verification
verify: build python-check test
	@echo "================================================================"
	@echo "Verification complete: Lean proofs and Python tests passed"
	@echo "================================================================"

## Check if venv exists, fail with helpful message if not
$(VENV_DIR):
	@echo "Error: venv not found. Run 'make python-install' first."
	@exit 1

## Clean targets
clean:
	$(LAKE) clean
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name ".pytest_cache" -delete

clean-all: clean
	rm -rf $(VENV_DIR)
	rm -rf $(OUTPUT_DIR)
	rm -rf .hypothesis


# Requires: python3
# Provides: bounded photodiode reconstruction and intervention checks; clean
# Writes: data/results.json
PYTHON ?= python3

.PHONY: check
check:
	mkdir -p data
	$(PYTHON) src/check_photodiode.py > data/results.json
	@cat data/results.json

.PHONY: clean
clean:
	rm -rf data
	find . -type d -name '__pycache__' -prune -exec rm -rf {} +

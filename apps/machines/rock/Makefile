# Requires: Python 3.10+ and Node.js for tests; matplotlib for build; Playwright and Chromium for test-browser
# Provides: model and explorer-data tests, optional browser tests, artifact regeneration
# Writes: explorers/data.js and figures/* (build)
PYTHON ?= python3
NODE ?= node

.PHONY: all build test test-browser clean
all: build
	$(MAKE) test
build:
	$(PYTHON) src/build_artifacts.py
test:
	$(PYTHON) -m unittest discover -s tests -v
	$(NODE) --check explorers/common.js
	$(NODE) --check explorers/trajectory.js
	$(NODE) --check explorers/interventions.js
	$(NODE) --check explorers/signatures.js
	$(NODE) tests/test_data.js
test-browser:
	$(NODE) tests/test_explorers.js
clean:
	rm -f explorers/data.js figures/*.svg figures/results.json

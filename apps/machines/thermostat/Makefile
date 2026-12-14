# Requires: python3, node; Graphviz dot for regenerating figures
# Provides: current model/explorer checks, relation tests, generated datasets, clean
# Writes: data/*, figures/{regulator,signatures,semaphores}/*, explorer reference JS; OUTPUT_DIR/*
PYTHON ?= python3
NODE ?= node

.PHONY: check check-model check-relations rebuild regulator-data signature-data semaphore-data archives-data research-relations verify-relations
check: check-model check-relations

check-model:
	$(PYTHON) src/thermostat_regulator_v3.py
	$(PYTHON) src/thermostat_regulator_v3.py --wear
	$(NODE) src/test_browser_model.js
	$(NODE) src/test_signature_explorers.js

check-relations:
	$(PYTHON) src/test_relation_evidence.py
	$(PYTHON) src/check_relations.py

research-relations:
	@test -n "$(OUTPUT_DIR)" || { echo 'Set OUTPUT_DIR to a fresh evidence directory' >&2; exit 2; }
	$(PYTHON) src/check_relations.py --output-dir "$(OUTPUT_DIR)"

verify-relations:
	@test -n "$(RUN_DIR)" || { echo 'Set RUN_DIR to an existing evidence directory' >&2; exit 2; }
	$(PYTHON) src/check_relations.py --verify "$(RUN_DIR)"

rebuild: regulator-data signature-data semaphore-data check-model

regulator-data:
	$(PYTHON) src/build_regulator.py
	$(PYTHON) src/plot_regulator.py

signature-data:
	$(PYTHON) src/build_signatures.py

semaphore-data:
	mkdir -p data/semaphores
	$(PYTHON) src/simulate_semaphores.py --output data/semaphores/simulation
	cp data/semaphores/simulation.svg figures/semaphores/simulation.svg

archives-data:
	$(MAKE) -C archives rebuild

.PHONY: clean
clean:
	$(MAKE) -C archives clean
	rm -rf data
	find . -type d -name '__pycache__' -prune -exec rm -rf {} +

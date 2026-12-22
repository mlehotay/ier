# Requires: python3, node, repository-root Make targets; Graphviz dot for regeneration
# Provides: combined machine checks; thermostat relations and replayable evidence; research regeneration; clean
# Writes: photodiode/data/results.json; thermostat/{data,figures,explorers}/*; OUTPUT_DIR/* (research-relations only)
PYTHON ?= python3

.PHONY: check check-relations research-relations verify-relations thermostat-research
check:
	$(MAKE) -C thermostat check-model
	$(MAKE) -C photodiode check
	$(MAKE) -C rock test
	$(MAKE) check-relations

check-relations:
	$(MAKE) -C thermostat check-relations

research-relations:
	@test -n "$(OUTPUT_DIR)" || { echo 'Set OUTPUT_DIR to a fresh evidence directory' >&2; exit 2; }
	$(MAKE) -C thermostat research-relations OUTPUT_DIR="$(abspath $(OUTPUT_DIR))"

verify-relations:
	@test -n "$(RUN_DIR)" || { echo 'Set RUN_DIR to an existing evidence directory' >&2; exit 2; }
	$(MAKE) -C thermostat verify-relations RUN_DIR="$(abspath $(RUN_DIR))"

thermostat-research:
	$(MAKE) -C thermostat rebuild

.PHONY: clean
clean:
	$(MAKE) -C thermostat clean
	$(MAKE) -C photodiode clean

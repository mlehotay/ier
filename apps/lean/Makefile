# Requires: Lean 4 command-line toolchain
# Provides: check-lean, check-thermostat, check-thermostat-parity, clean, clean-lean
# Writes: $(LEAN_BUILD_DIR)/{IER-unity,thermostat}.olean

LEAN_SOURCE_DIR := $(abspath $(dir $(lastword $(MAKEFILE_LIST))))

LEAN ?= lean
LEAN_BUILD_DIR ?= build/lean

.PHONY: check-lean check-thermostat check-thermostat-parity clean-lean
check-lean: check-thermostat ## Check exploratory IER Lean proofs and report axiom dependencies
	@mkdir -p "$(LEAN_BUILD_DIR)"
	$(LEAN) -o "$(LEAN_BUILD_DIR)/IER-unity.olean" "$(LEAN_SOURCE_DIR)/IER-unity.lean"
	$(LEAN) "$(LEAN_SOURCE_DIR)/IER-slack.lean"
	LEAN_PATH="$(abspath $(LEAN_BUILD_DIR))" $(LEAN) "$(LEAN_SOURCE_DIR)/vector-pickup.lean"
	$(LEAN) "$(LEAN_SOURCE_DIR)/epistemic-kettle.lean"

check-thermostat: ## Check the exact thermostat recurrence and bounded relation proofs
	@mkdir -p "$(LEAN_BUILD_DIR)"
	$(LEAN) -o "$(LEAN_BUILD_DIR)/thermostat.olean" "$(LEAN_SOURCE_DIR)/thermostat.lean"

check-thermostat-parity: check-thermostat ## Compare Lean with the sibling Machines Python model
	LEAN_PATH="$(abspath $(LEAN_BUILD_DIR))" python3 "$(LEAN_SOURCE_DIR)/check_thermostat.py" --lean "$(LEAN)"

.PHONY: clean
clean: clean-lean

clean-lean: ## Remove generated Lean artifacts from build and example directories
	@for dir in "$(LEAN_BUILD_DIR)" "$(LEAN_SOURCE_DIR)"; do \
		if [ -d "$$dir" ]; then \
			find "$$dir" -type f \( -name '*.olean' -o -name '*.ilean' \) -print -delete; \
		fi; \
	done

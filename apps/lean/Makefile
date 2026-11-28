# Requires: Lean 4 command-line toolchain
# Provides: check-lean, clean-lean
# Writes: $(LEAN_BUILD_DIR)/IER-unity.olean

LEAN_SOURCE_DIR := $(abspath $(dir $(lastword $(MAKEFILE_LIST))))

LEAN ?= lean
LEAN_BUILD_DIR ?= build/lean

.PHONY: check-lean clean-lean
check-lean: ## Check exploratory IER Lean proofs and report axiom dependencies
	@mkdir -p "$(LEAN_BUILD_DIR)"
	$(LEAN) -o "$(LEAN_BUILD_DIR)/IER-unity.olean" "$(LEAN_SOURCE_DIR)/IER-unity.lean"
	$(LEAN) "$(LEAN_SOURCE_DIR)/IER-slack.lean"
	LEAN_PATH="$(abspath $(LEAN_BUILD_DIR))" $(LEAN) "$(LEAN_SOURCE_DIR)/vector-pickup.lean"
	$(LEAN) "$(LEAN_SOURCE_DIR)/epistemic-kettle.lean"

clean-lean: ## Remove generated Lean artifacts from build and example directories
	@for dir in "$(LEAN_BUILD_DIR)" "$(LEAN_SOURCE_DIR)"; do \
		if [ -d "$$dir" ]; then \
			find "$$dir" -type f \( -name '*.olean' -o -name '*.ilean' \) -print -delete; \
		fi; \
	done

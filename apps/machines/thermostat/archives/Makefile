# Requires: python3; Graphviz dot for archived choice-space figures
# Provides: byte-preserved v1/v2 checks and regeneration of historical datasets; clean
# Writes: data/*, figures/{choice,directional,inherited}/*, explorers/choice-history.html
PYTHON ?= python3

.PHONY: check trace organization rebuild choice-space directional-domain inherited-geometry
check: trace organization

trace:
	$(PYTHON) v1.py

organization:
	$(PYTHON) v2.py

rebuild: choice-space inherited-geometry

choice-space:
	$(PYTHON) src/build_choice_space.py

directional-domain:
	$(PYTHON) src/build_directional_domain.py
	$(PYTHON) src/render_directional.py

inherited-geometry: directional-domain
	$(PYTHON) src/build_inherited_geometry.py
	$(PYTHON) src/render_history.py

.PHONY: clean
clean:
	rm -rf data
	find . -type d -name '__pycache__' -prune -exec rm -rf {} +

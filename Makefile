.DEFAULT_GOAL := check
.PHONY: bundle check

## bundle: refresh the concept copy and record templates distributed with the skills
bundle:
	@uv run -q tools/bundle_theory.py

## check: validate the bundle, links and anchors, templates, skill resources, plugin metadata and example records
check:
	@uv run -q tools/bundle_theory.py --check
	@uv run -q tools/check_links.py
	@uv run -q tools/check_templates.py
	@uv run -q tests/test_tools.py

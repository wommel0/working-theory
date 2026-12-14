.DEFAULT_GOAL := check
.PHONY: bundle check-bundle check

## bundle: refresh the theory and record templates distributed with the skills
bundle:
	@python3 -I tools/bundle_theory.py

## check-bundle: verify generated copies without modifying them
check-bundle:
	@python3 -I tools/bundle_theory.py --check

## check: validate the bundle, links and anchors, templates, skill resources, installer, plugin metadata and example records (requires PyYAML)
check: check-bundle
	@python3 -I tools/check_links.py
	@python3 -I tools/check_templates.py
	@python3 -I tests/test_install.py

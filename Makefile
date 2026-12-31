PYTHON ?= python3
AGDA ?= agda

.PHONY: test check verify generate agda dist verify-dist

test: check
	$(PYTHON) -m unittest -v

check:
	$(PYTHON) -m casaubon check

generate:
	$(PYTHON) -m casaubon generate

agda:
	cd agda && $(AGDA) --no-libraries All.agda

verify: test agda

dist: test
	$(PYTHON) scripts/package.py

# Build the archive once, then test its contents outside this checkout.
verify-dist:
	$(PYTHON) scripts/verify_dist.py --agda "$(AGDA)"

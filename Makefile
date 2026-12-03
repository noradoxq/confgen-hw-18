PYTHON ?= python
export PYTHONPATH := src

.PHONY: install test run

install:
	$(PYTHON) -m pip install -r requirements.txt

test:
	$(PYTHON) -m unittest discover -s tests -v

run:
	$(PYTHON) -m cfg2yaml -i examples/network.conf -o network.yaml
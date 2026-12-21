PYTHON ?= python
LOCKFILE := $(dir $(lastword $(MAKEFILE_LIST)))requirements.lock.txt
VENV_PYTHON := .venv/bin/python
ifeq ($(OS),Windows_NT)
VENV_PYTHON := .venv/Scripts/python.exe
endif

.PHONY: setup test clean
setup:
	$(PYTHON) -m venv .venv
	$(VENV_PYTHON) -m pip install -r $(LOCKFILE)

test:
	$(VENV_PYTHON) -m unittest discover -s tests -v

clean:
	rm -rf .venv

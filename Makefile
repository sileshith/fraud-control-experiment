.PHONY: test demo
OUT ?= outputs/make_demo
test:
	python -m unittest discover -s tests -v
demo:
	bash scripts/run_demo.sh "$(OUT)"

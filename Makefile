.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1950 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1950 demo
grafico:
	./bin/ara1950 grafico assets/grafico.svg
serve:
	./bin/ara1950 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1950 grafico /tmp/ara1950-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1950-grafico-check.svg
	./bin/ara1950 demo > /dev/null
	./bin/ara1950 plan exemplo/churrasco.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

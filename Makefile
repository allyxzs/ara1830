.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1830 demo
grafico:
	./bin/ara1830 grafico assets/grafico.svg
serve:
	./bin/ara1830 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1830 grafico /tmp/ara1830-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1830-grafico-check.svg
	./bin/ara1830 demo > /dev/null
	./bin/ara1830 plan exemplo/museums.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

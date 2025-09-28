.PHONY: test run quality
test:
	pytest -q
run:
	uvicorn app.main:app --reload
quality:
	./scripts/quality.sh

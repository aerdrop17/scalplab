.PHONY: test rr top-gainers
test:
	python3 tests/test_rr.py
	python3 tests/test_autotrade_gate.py
	python3 tests/test_adapters.py
rr:
	python3 scalplab.py rr --entry 0.2611 --sl 0.2588 --tp 0.2649
top-gainers:
	python3 scalplab.py top-gainers

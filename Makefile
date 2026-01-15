all: test_1/out.svg

test_1/out.svg: test_1/gen.py
	python3 test_1/gen.py
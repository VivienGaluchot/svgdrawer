all: test_1/out.svg	test_2/out.svg

test_1/out.svg: test_1/gen.py
	python3 test_1/gen.py test_1/out.svg
	
test_2/out.svg: test_2/gen.py
	python3 test_2/gen.py test_2/out.svg
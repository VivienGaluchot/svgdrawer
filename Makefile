all: out/test_1.svg	out/test_2.svg out/test_3.svg

clean:
	rm -rf out

out:
	mkdir -p $@

out/%.svg: src/%/gen.py out
	python3 $< $@
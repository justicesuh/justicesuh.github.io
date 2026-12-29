.PHONY: build serve clean

build:
	pelican -s pelicanconf.py

serve:
	pelican -s pelicanconf.py --listen --autoreload

clean:
	rm -rf output

CURRENT_DIRECTORY := $(shell pwd)

begin: start

start:
	@python fixture_set_pk.py

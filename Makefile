default:

develop:
	virtualenv .teamspotter
	@echo "Go into the virtualenv now. You can type:"
	@echo ". .teamspotter/bin/activate"

install:
	python setup.py develop

test:
	pytest tests

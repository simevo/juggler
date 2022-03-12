all:
	yarnpkg
	cp node_modules/bootstrap/dist/css/bootstrap.min.css juggler/static/css/.
	cp node_modules/bootstrap/dist/css/bootstrap.min.css.map juggler/static/css/.
	cp node_modules/bootstrap/dist/js/bootstrap.min.js juggler/static/js/.
	cp node_modules/bootstrap/dist/js/bootstrap.min.js.map juggler/static/js/.

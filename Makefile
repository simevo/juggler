all:
	yarnpkg
	cp node_modules/bootstrap/dist/css/bootstrap.min.css juggler/static/css/.
	cp node_modules/bootstrap/dist/css/bootstrap.min.css.map juggler/static/css/.
	cp node_modules/bootstrap/dist/js/bootstrap.min.js juggler/static/js/.
	cp node_modules/bootstrap/dist/js/bootstrap.min.js.map juggler/static/js/.
	cp node_modules/bootstrap-social/bootstrap-social.css juggler/static/css/.
	cp node_modules/font-awesome/css/font-awesome.css juggler/static/css/.
	cp node_modules/font-awesome/css/font-awesome.min.css juggler/static/css/.
	cp node_modules/font-awesome/css/font-awesome.css.map juggler/static/css/.
	cp node_modules/font-awesome/fonts/fontawesome-webfont.woff2 juggler/static/fonts/.
	cp node_modules/font-awesome/fonts/fontawesome-webfont.woff juggler/static/fonts/.
	cp node_modules/font-awesome/fonts/fontawesome-webfont.ttf juggler/static/fonts/.
	cp node_modules/font-awesome/fonts/fontawesome-webfont.eot juggler/static/fonts/.
	cp node_modules/font-awesome/fonts/fontawesome-webfont.svg juggler/static/fonts/.
	cp node_modules/alpinejs/dist/cdn.min.js juggler/static/js/alpine.js

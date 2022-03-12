# Juggler

Manages multi-instance apps hosted on a Kubernetes cluster

[![Built with Cookiecutter Django](https://img.shields.io/badge/built%20with-Cookiecutter%20Django-ff69b4.svg?logo=cookiecutter)](https://github.com/cookiecutter/cookiecutter-django/)
[![Black code style](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/ambv/black)

License: GNU AGPLv3

## Settings

See the [Cookiecutter Django settings reference](http://cookiecutter-django.readthedocs.io/en/latest/settings.html)

## Basic Commands

### Starting the web-app

To start the web-app in development mode, run:

    docker-compose -f local.yml up

Now you can:

- Open the web-app: [http://localhost:8000](http://localhost:8000)

- Open the Django REST framework API Root: [http://localhost:8000/api/](http://localhost:8000/api/)

- Open the Django administration Site (use superuser account credentials, see below): [http://localhost:8000/admin/](http://localhost:8000/admin/)

- Open the project documentation: [http://localhost:9000/](http://localhost:9000/)

- Browse the database schema and tables with [Adminer](https://www.adminer.org/): [http://localhost:8090](http://localhost:8090/?pgsql=postgres&username=KKwSIxdDqCvoiQSrDfXGOqIBApCddGfr&db=juggler&ns=public) (use credentials from `.envs/.local/.postgres`)

- Access the PostgreSQL database with `PGPASSWORD=1jhwmhpM192HgVkdcC9r4oqe1uPhc2NJOrsQdQtThxEe1byN0hFd2XGluDBk9JoO psql -p 5433 -h localhost -U KKwSIxdDqCvoiQSrDfXGOqIBApCddGfr juggler`.

### Setting Up Your Users

-   To create a **normal user account**, just go to Sign Up and fill out the form. Once you submit it, you'll see a "Verify Your E-mail Address" page. Go to your console to see a simulated email verification message. Copy the link into your browser. Now the user's email should be verified and ready to go.

-   To create a **superuser account**, use this command [inside the django service](https://docs.docker.com/compose/reference/exec/):

        docker-compose -f local.yml run --rm django python manage.py createsuperuser --email root@example.com --username root

For convenience, you can keep your normal user logged in on Chrome and your superuser logged in on Firefox (or similar), so that you can see how the site behaves for both kinds of users.

### Type checks

Running type checks with mypy:

    docker-compose -f local.yml run --rm django mypy juggler

### Test coverage

To run the tests, check your test coverage, and generate an HTML coverage report:

    docker-compose -f local.yml run --rm django coverage run -m pytest
    docker-compose -f local.yml run --rm django coverage html
    open htmlcov/index.html

#### Running tests with pytest

    docker-compose -f local.yml run --rm django pytest

### Live reloading and Sass CSS compilation

See [Live reloading and SASS compilation](http://cookiecutter-django.readthedocs.io/en/latest/live-reloading-and-sass-compilation.html).

## Deployment

The following details how to deploy this application.

### Docker

See detailed [cookiecutter-django Docker documentation](http://cookiecutter-django.readthedocs.io/en/latest/deployment-with-docker.html).

## Updating JavaScript dependencies

JS and CSS dependencies are managed with `yarnpkg` and the files are put in place with `make` then checked into the repo.

In this way the files are vendored and the repo is self-sufficient, but it's easy to upgrade them and add new dependencies.

To **upgrade** the dependencies:

    yarnpkg upgrade

then reinstall them:

    make

To **add a new dependency**, install it with `yarnpkg add ...` or `yarnpkg add -D ...`, update the `Makefile` to put in place the files you need and `git add ...` them.

Dont't forget to commit your changes!

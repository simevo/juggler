# Juggler - Manages multi-instance apps hosted on a Kubernetes cluster

Juggler is a server-side-rendered web-app implemented with Django 4 + ASGI that acts as a gatekeeper to secondary web-apps hosted on a Kubernetes cluster in a multi-instance (i.e. each users get her own instance) fashion.

## Project structure

- **documentation** content is in `docs/` dir (mixed [reStructuredText](https://docutils.sourceforge.io/rst.html) and [Markdown](https://daringfireball.net/projects/markdown/) formats)

- `compose/` and `.dockerignore`: **docker** setup

- `local.yml` and `production.yml`: **docker-compose** files for local development and deployment

- `requirements/`: specifies the 3rd-party Python libraries used and their versions

- `config/`, `setup.cfg` and `.envs/`: **configuration** files

- `manage.py`: the main **entry point** to start, stop and control the apps

- `juggler/`: where the Python source code for the apps resides

## Getting Started

To run juggler locally, read the [User Guide](docs/usage.md).

If you want to hack on this code, read the [Developer Guide](docs/development.md).

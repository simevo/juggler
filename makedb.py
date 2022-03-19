#!/usr/bin/env python3
# coding=utf-8

import os
import shutil
import uuid

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.local")
django.setup()

try:
    from juggler.webapps.models import Status, Webapp
except ImportError:
    # The above import may fail for some other reason. Ensure that the
    # issue is really that Django is missing to avoid masking other
    # exceptions on Python 2.
    raise ImportError(
        "Couldn't import Django. Are you sure it's installed and "
        "available on your PYTHONPATH environment variable? Did you "
        "forget to activate a virtual environment?"
    )


if os.path.isdir("juggler/media"):
    print("`juggler/media` directory already exist")
else:
    os.mkdir(os.path.join("juggler", "media"))
if os.path.isdir("juggler/media/icons"):
    print("`juggler/media/icons` directory already exist")
else:
    os.mkdir(os.path.join("juggler/media", "icons"))
shutil.copyfile(
    "juggler/static/images/demo-react.ico", "juggler/media/icons/demo-react.ico"
)
shutil.copyfile(
    "juggler/static/images/vue_app2.ico", "juggler/media/icons/vue_app2.ico"
)

Webapp.objects.create(
    id=uuid.uuid4(),
    name="demo-react-public",
    icon="icons/demo-react.ico",
    url="https://gitlab.com/simevo/demo-react",
    duration_hour=1,
    template="apiVersion: v1\nkind: Service\nmetadata:\n  labels:\n    app: demo-react\n  name: demo-react\nspec:\n  ports:\n    - port: 80\n      targetPort: 80\n  selector:\n    app: demo-react\n  type: NodePort\n---\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  labels:\n    app: demo-react\n  name: demo-react\nspec:\n  replicas: 1\n  selector:\n    matchLabels:\n      app: demo-react\n  template:\n    metadata:\n      labels:\n        app: demo-react\n    spec:\n      containers:\n        - image: registry.gitlab.com/simevo/demo-react/demo-react:latest\n          name: demo-react\n          ports:\n            - containerPort: 80\n          resources: {}\n          tty: true\n      restartPolicy: Always\n",
    public_boolean=True,
    selector="I don't know",
)
Webapp.objects.create(
    id=uuid.uuid4(),
    name="demo-react-private",
    icon="icons/demo-react.ico",
    url="https://gitlab.com/simevo/demo-react",
    duration_hour=1,
    template="apiVersion: v1\nkind: Service\nmetadata:\n  labels:\n    app: demo-react\n  name: demo-react\nspec:\n  ports:\n    - port: 80\n      targetPort: 80\n  selector:\n    app: demo-react\n  type: NodePort\n---\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  labels:\n    app: demo-react\n  name: demo-react\nspec:\n  replicas: 1\n  selector:\n    matchLabels:\n      app: demo-react\n  template:\n    metadata:\n      labels:\n        app: demo-react\n    spec:\n      containers:\n        - image: registry.gitlab.com/simevo/demo-react/demo-react:latest\n          name: demo-react\n          ports:\n            - containerPort: 80\n          resources: {}\n          tty: true\n      restartPolicy: Always\n",
    public_boolean=False,
    selector="I don't know",
)
Webapp.objects.create(
    id=uuid.uuid4(),
    name="webapp2-public",
    icon="icons/vue_app2.ico",
    url="https://gitlab.com/simevo/webapp2",
    duration_hour=1,
    template="apiVersion: v1\nkind: Service\nmetadata:\n  labels:\n    app: webapp2\n  name: webapp2\nspec:\n  ports:\n    - port: 80\n      targetPort: 80\n  selector:\n    app: webapp2\n  type: NodePort\n---\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  labels:\n    app: webapp2\n  name: webapp2\nspec:\n  replicas: 1\n  selector:\n    matchLabels:\n      app: webapp2\n  template:\n    metadata:\n      labels:\n        app: webapp2\n    spec:\n      containers:\n        - image: registry.gitlab.com/simevo/webapp2/frontend:latest\n          name: webapp2\n          ports:\n            - containerPort: 80\n          resources: {}\n          tty: true\n      restartPolicy: Always\n",
    public_boolean=True,
    selector="I don't know",
)
Webapp.objects.create(
    id=uuid.uuid4(),
    name="webapp2-private",
    icon="icons/vue_app2.ico",
    url="https://gitlab.com/simevo/webapp2",
    duration_hour=1,
    template="apiVersion: v1\nkind: Service\nmetadata:\n  labels:\n    app: webapp2\n  name: webapp2\nspec:\n  ports:\n    - port: 80\n      targetPort: 80\n  selector:\n    app: webapp2\n  type: NodePort\n---\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  labels:\n    app: webapp2\n  name: webapp2\nspec:\n  replicas: 1\n  selector:\n    matchLabels:\n      app: webapp2\n  template:\n    metadata:\n      labels:\n        app: webapp2\n    spec:\n      containers:\n        - image: registry.gitlab.com/simevo/webapp2/frontend:latest\n          name: webapp2\n          ports:\n            - containerPort: 80\n          resources: {}\n          tty: true\n      restartPolicy: Always\n",
    public_boolean=False,
    selector="I don't know",
)
Status.objects.create(id="STARTING", description="Instance is starting now")
Status.objects.create(id="ALIVE", description="Instance is alive")
Status.objects.create(id="DEAD", description="Instance is dead")

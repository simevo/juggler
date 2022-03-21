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

demo_react_deployment = """apiVersion: v1
kind: Service
metadata:
  labels:
    app: demo-react
  name: demo-react
spec:
  ports:
    - port: 80
      targetPort: 80
  selector:
    app: demo-react
  type: NodePort
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: demo-react
  name: demo-react
spec:
  replicas: 1
  selector:
    matchLabels:
      app: demo-react
  template:
    metadata:
      labels:
        app: demo-react
    spec:
      containers:
        - image: registry.gitlab.com/simevo/demo-react/demo-react:latest
          name: demo-react
          ports:
            - containerPort: 80
          resources: {}
          tty: true
      restartPolicy: Always"""

Webapp.objects.create(
    id=uuid.uuid4(),
    name="demo-react-public",
    icon="icons/demo-react.ico",
    url="https://gitlab.com/simevo/demo-react",
    duration_hour=1,
    template=demo_react_deployment,
    public_boolean=True,
    selector="I don't know",
)
Webapp.objects.create(
    id=uuid.uuid4(),
    name="demo-react-private",
    icon="icons/demo-react.ico",
    url="https://gitlab.com/simevo/demo-react",
    duration_hour=1,
    template=demo_react_deployment,
    public_boolean=False,
    selector="I don't know",
)

webapp2_deployment = """apiVersion: v1
kind: Service
metadata:
  labels:
    app: webapp2
  name: webapp2
spec:
  ports:
    - port: 80
      targetPort: 80
  selector:
    app: webapp2
  type: NodePort
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: webapp2
  name: webapp2
spec:
  replicas: 1
  selector:
    matchLabels:
      app: webapp2
  template:
    metadata:
      labels:
        app: webapp2
    spec:
      containers:
        - image: registry.gitlab.com/simevo/webapp2/frontend:latest
          name: webapp2
          ports:
            - containerPort: 80
          resources: {}
          tty: true
          env:
            - name: BASE_URL
              value: "test"
      restartPolicy: Always"""

Webapp.objects.create(
    id=uuid.uuid4(),
    name="webapp2-public",
    icon="icons/vue_app2.ico",
    url="https://gitlab.com/simevo/webapp2",
    duration_hour=1,
    template=webapp2_deployment,
    public_boolean=True,
    selector="I don't know",
)
Webapp.objects.create(
    id=uuid.uuid4(),
    name="webapp2-private",
    icon="icons/vue_app2.ico",
    url="https://gitlab.com/simevo/webapp2",
    duration_hour=1,
    template=webapp2_deployment,
    public_boolean=False,
    selector="I don't know",
)
Status.objects.create(id="STARTING", description="Instance is starting now")
Status.objects.create(id="ALIVE", description="Instance is alive")
Status.objects.create(id="DEAD", description="Instance is dead")

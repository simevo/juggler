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


if os.path.isdir("staticfiles/media"):
    print("`staticfiles/media` directory already exist")
else:
    os.mkdir(os.path.join("staticfiles", "media"))
if os.path.isdir("staticfiles/media/icons"):
    print("`staticfiles/media/icons` directory already exist")
else:
    os.mkdir(os.path.join("staticfiles/media", "icons"))
shutil.copyfile(
    "juggler/static/images/demo-react.ico", "staticfiles/media/icons/demo-react.ico"
)
shutil.copyfile(
    "juggler/static/images/vue_app2.ico", "staticfiles/media/icons/vue_app2.ico"
)

demo_react_deployment = """apiVersion: v1
kind: Service
metadata:
  labels:
    app: {{webapp_name}}-{{webapp_id}}
  name: {{webapp_name}}-{{webapp_id}}
spec:
  ports:
    - port: 80
      targetPort: 80
      nodePort: {{nodeport}}
  selector:
    app: {{webapp_name}}-{{webapp_id}}
  type: NodePort
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: {{webapp_name}}-{{webapp_id}}
  name: {{webapp_name}}-{{webapp_id}}
spec:
  replicas: 1
  selector:
    matchLabels:
      app: {{webapp_name}}-{{webapp_id}}
  template:
    metadata:
      labels:
        app: {{webapp_name}}-{{webapp_id}}
    spec:
      containers:
        - image: registry.gitlab.com/simevo/demo-react/demo-react:latest
          name: {{webapp_name}}-{{webapp_id}}
          ports:
            - containerPort: 80
          resources: {}
          tty: true
      restartPolicy: Always"""

demo_react_proxy = """location /{{ random_app_id }}/ {
  proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
  proxy_set_header Host $host;
  proxy_pass http://{{ minikube_ip }}:{{ nodeport }}/;
  proxy_redirect default;
}"""

Webapp.objects.create(
    id=uuid.uuid4(),
    name="demo-react-public",
    icon="icons/demo-react.ico",
    url="https://gitlab.com/simevo/demo-react",
    duration_hour=1,
    template=demo_react_deployment,
    public_boolean=True,
    proxy_template=demo_react_proxy,
)
Webapp.objects.create(
    id=uuid.uuid4(),
    name="demo-react-private",
    icon="icons/demo-react.ico",
    url="https://gitlab.com/simevo/demo-react",
    duration_hour=1,
    template=demo_react_deployment,
    public_boolean=False,
    proxy_template=demo_react_proxy,
)

webapp2_deployment = """apiVersion: v1
kind: Service
metadata:
  labels:
    app: {{webapp_name}}-{{webapp_id}}
  name: {{webapp_name}}-{{webapp_id}}
spec:
  ports:
    - port: 80
      targetPort: 80
      nodePort: {{nodeport}}
  selector:
    app: {{webapp_name}}-{{webapp_id}}
  type: NodePort
---
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: {{webapp_name}}-{{webapp_id}}
  name: {{webapp_name}}-{{webapp_id}}
spec:
  replicas: 1
  selector:
    matchLabels:
      app: {{webapp_name}}-{{webapp_id}}
  template:
    metadata:
      labels:
        app: {{webapp_name}}-{{webapp_id}}
    spec:
      containers:
        - image: registry.gitlab.com/simevo/webapp2/frontend:latest
          name: {{webapp_name}}-{{webapp_id}}
          ports:
            - containerPort: 80
          resources: {}
          tty: true
          imagePullPolicy: Always
          env:
            - name: BASE_URL
              value: {{webapp_id}}
            - name: PUBLIC_KEY
              value: "{{public_key}}"
            - name: SERVER_ADDRESS
              value: "{{server_address}}"
      restartPolicy: Always"""

webapp2_proxy = """location /{{ random_app_id }}/ {
  proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
  proxy_set_header Host $host;
  proxy_pass http://{{ minikube_ip }}:{{ nodeport }}/{{ random_app_id }}/;
  proxy_redirect default;
}"""

Webapp.objects.create(
    id=uuid.uuid4(),
    name="webapp2-public",
    icon="icons/vue_app2.ico",
    url="https://gitlab.com/simevo/webapp2",
    duration_hour=1,
    template=webapp2_deployment,
    public_boolean=True,
    proxy_template=webapp2_proxy,
)
Webapp.objects.create(
    id=uuid.uuid4(),
    name="webapp2-private",
    icon="icons/vue_app2.ico",
    url="https://gitlab.com/simevo/webapp2",
    duration_hour=1,
    template=webapp2_deployment,
    public_boolean=False,
    proxy_template=webapp2_proxy,
)
Status.objects.create(id="STARTING", description="Instance is starting now")
Status.objects.create(id="ALIVE", description="Instance is alive")
Status.objects.create(id="DEAD", description="Instance is dead")

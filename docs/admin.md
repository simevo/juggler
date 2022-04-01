# Juggler System Administraton Guide

This document details how to manage a Juggler instance.

Log in to the Juggler admin page as a superuser or staff user at [http://localhost:8000/admin](http://localhost:8000/admin) (for local development) or [https://saas.example.com/admin](https://saas.example.com/admin) (for production).

Edit the `Webapps.webapp` model and add your own secondary web-apps; to configure one you'll need:

- `name`
- `icon` (preferred: SVG format); after you have added/modified the icon, restart the `juggler` service
- `url`: link with additional info on the web-app
- `duration`: time in hoursafter which instances will be killed
- `template`: insert here the k8s `deployment.yml` (Service + Deployment) 
- `public`: if true, the app will be visible to all logged-in users; otherwise it will be visible only to those users associated to the app in the `Webapps.userapp` model
- `proxy` template: a nginx location snippet

In the deployment and proxy template you can use the following variables with Django's [double-curly-braces syntax](https://docs.djangoproject.com/en/4.0/topics/templates/#variables):

- `minikube_ip`: the IP of the minikube container or the configured external IP for a real kubernetes cluster
- `nodeport`: the port in the 30000-32767 range where the exposed service will be available from the `minikube_ip`
- `public_key`: public RSA key which will be used to sign the OIDC JWT using the RS256 algorithm
- `server_address`: full base address of the Juggler instance, i.e. http://localhost:8000 or `https://saas.example.com`
- `webapp_id`: random UUID which will is assigned to each instance and which is part of the instance public address, i.e. [http://localhost:8000/47edfce2-e838-46cd-8bbf-81a01e49457c](http://localhost:8000/47edfce2-e838-46cd-8bbf-81a01e49457c) (example address)
- `webapp_name`: the name of the secondary web-app as set in the `Webapps.webapp` model

For non-public secondary web-apps, configure which users will see which app by editing the `Webapps.userapp` model.

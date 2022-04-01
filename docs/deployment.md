# Juggler Deployment Guide

This document details how to deploy Juggler to production.

[[ TOC ]]

## Preprequisites

**Sandbox** and **production** installs are preferably done with [ansible](https://www.ansible.com/), minimum required version is 2.10.

Ansible must be called with the [COLLECTIONS_PATH](https://docs.ansible.com/ansible/latest/reference_appendices/config.html#collections-paths) option set the directory where the collections are located (rather than in the default location `~/.ansible`).

Install it on the control host:

- Debian 11 (bullseye): `sudo apt install ansible`

- macOS:

 - `brew install ansible`
 
 - alternate [using pip](https://docs.ansible.com/ansible/latest/installation_guide/intro_installation.html#installing-ansible-on-macos)

Then set-up a dedicated Debian 11 (bullseye) machine as a lxc / nspawn container, VirtualBox Virtual Machine (VM), cloud-hosted Virtual Private Server (VPS) or baremetal machine; for local tests and development, an lxc container is OK.

Assuming the dedicated machine can be reached as `192.168.1.100`, make sure your `/etc/hosts` has something like:

```
192.168.1.100   saas.simevo.com
```

Set up passwordless ssh access for user `root` to the target, then install ansibile prerequisites:

    ssh root@saas.simevo.com apt update
    ssh root@saas.simevo.com apt install -y python3

## Install juggler

Launch the install with:

    ANSIBLE_COLLECTIONS_PATH="$PWD/ansible" ansible-playbook -i ansible/hosts ansible/sandbox.yml

## Kubernetes cluster

To run Juggler in production, you need to:

- configure access to a real kubernetes cluster (ideally billed on a pay-per-pod fashion) for the `juggler` user

- set up a non-ephemeral external IP address for your cluster (this must be saved in the `CLUSTER_IP` environment variable), example for GKC it would be [a regional static IP address](https://cloud.google.com/kubernetes-engine/docs/tutorials/configuring-domain-name-static-ip=

- open the port range 30000-32767 on this public IP address, for example [for GKC you need to use the command](https://cloud.google.com/kubernetes-engine/docs/how-to/exposing-apps):

      gcloud compute firewall-rules create test-node-port --project my-project-112233 --allow tcp:30000-32767

With the real kubernetes cluster the pods hop between the nodes of the cluster, but the `NodePort` service makes them available from the configured external IP, each on a different port.

## Manual steps

Create the `saas.simevo.com:/srv/juggler/.env` file:

    DJANGO_SETTINGS_MODULE=config.settings.production
    DJANGO_SECRET_KEY=aaaaaaaaaaaaaaaaaaaaa
    DJANGO_ALLOWED_HOSTS=saas.simevo.com
    DATABASE_URL=postgres://juggler:juggler@127.0.0.1:5432/juggler
    REDIS_URL=redis://127.0.0.1:6379/1
    DJANGO_ADMIN_URL=admin/
    CLUSTER_IP=34.118.87.22
    DJANGO_ACCOUNT_ALLOW_REGISTRATION=True

For getting the verification email if the MTA fails:

    cat /var/log/exim4/mainlog
    cat /var/spool/exim4/input/1nZK6q-000K7J-3t-D

Manually populate the DB:

    scp makedb.py root@saas.simevo.com:/srv/juggler/.
    ./makedb.py

Other stuff:

    hostnamectl set-hostname saas.simevo.com
    cat /etc/hosts
    127.0.0.1 localhost 
    127.0.1.1 saas.simevo.com
    ...
    hostname --fqdn
    systemctl restart exim4

    echo "My message" | mail -s subject paolo.greppi@libpf.com

    chown juggler:juggler juggler/media/deployments/
    mkdir /srv/juggler/webapps
    chown juggler:juggler /srv/juggler/webapps
    ln -s /srv/juggler/webapps /etc/nginx/webapps

    mkdir /srv/juggler/staticfiles
    chown juggler:juggler /srv/juggler/staticfiles
    python manage.py collectstatic --noinput
    python manage.py migrate

Install `gcloud` tools as per https://cloud.google.com/sdk/docs/install#deb.

Configure k8s as per https://console.cloud.google.com/kubernetes/config.

## Galaxy dependencies

Ansible galaxy is configured with a [YAML role requirements file](https://docs.ansible.com/ansible/latest/user_guide/collections_using.html), the necessary collections have been installed with:

    ANSIBLE_COLLECTIONS_PATH="$PWD/ansible" ansible-galaxy install -r ansible/requirements.yml

and are checked into the repository. To force re-download from galaxy [while we wait for the ansible-galaxy update option](https://github.com/ansible/proposals/issues/23):

    rm -rf ansible/collections
    ANSIBLE_COLLECTIONS_PATH="$PWD/ansible" ansible-galaxy install --force -r ansible/requirements.yml

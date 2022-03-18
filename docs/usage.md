# Juggler User Guide

To test Juggler locally, you need a test kubernetes cluster to play with; **minikube** is highly recommended for this purpose, and this guide assumes you want to use that.

## Install and start

### Preprequisites

So set up [the Kubernetes tools](https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/) and [minikube](https://minikube.sigs.k8s.io/docs/start/) on your computer.

Now edit `~/.kube/config` to have relative references for `~/.minikube` in `clusters.cluster.certificate-authority`, `users.user.client-certificate` and `users.user.client-key` keys (i.e. instead of `/home/<USERNAME>/.minikube/profiles/minikube/client.key`, set `../.minikube/profiles/minikube/client.key` etc.).

After these config changes, verify that you can still connect to the k8s cluster with: `kubectl get po -A`.

### Start the web-app

To start the web-app locally, run:

    docker-compose -f local.yml up

### Set up your users

- To create a **normal user account**, just go to Sign Up and fill out the form. Once you submit it, you'll see a "Verify Your E-mail Address" page. Go to your console to see a simulated email verification message. Copy the link into your browser. Now the user's email should be verified and ready to go.

- To create a **superuser account**, use this command [inside the django service](https://docs.docker.com/compose/reference/exec/):

        docker-compose -f local.yml run --rm django python manage.py createsuperuser --email root@example.com --username root

For convenience, you can keep your normal user logged in on Chrome and your superuser logged in on Firefox (or similar), so that you can see how the site behaves for both kinds of users.

### Connect juggler to minikube

Connect the docker containers where the **juggler backend** and **nginx** are running with the minikube cluster using the command:

    docker network connect minikube juggler_local_django
    docker network connect minikube juggler_local_front

To modify database, run this command:
        docker-compose -f local.yml run --rm django python makedb.py
        (After running "docker-compose -f local.yml up")

(optional) now verify that you can connect to the k8s cluster from within the docker container where the juggler backend is running with:

    docker-compose -f local.yml exec django bash
    apt update
    apt install iputils-ping curl
    curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
    chmod u+x kubectl
    mv kubectl /usr/bin/.
    kubectl get po -A

### Populate the webapp table

Before you can use the webapp, you as a superuser must publish some secondary web-apps that users can play with. We have a couple you can use as playground:

- [https://gitlab.com/simevo/webapp2/](https://gitlab.com/simevo/webapp2/)
- [https://gitlab.com/simevo/demo-react](https://gitlab.com/simevo/demo-react)

but you can use any app, provided docker images are published and public, and there is a `deployment.yml` template available.

Create the secondary web-app in the Django admin (log in with the superuser account created before): [http://localhost:8000/admin/webapps/webapp/](http://localhost:8000/admin/webapps/webapp/).

## Usage

Log in to juggler as a normal user at [http://localhost:8000](http://localhost:8000); you'll be offered a list of secondary web-apps that you can run.

When you selects a web-app for the first time, juggler starts showing a spinner and does some preparation in the background.

After a while, the spinner disappears and your browser changes location to [http://localhost:8000/47edfce2-e838-46cd-8bbf-81a01e49457c](http://localhost:8000/47edfce2-e838-46cd-8bbf-81a01e49457c) (example address), where you can use your own reserved instance of the chosen web-app.

If the secondary webapp allows it, you can also freely share links to your instance with your colleagues.

If you go back to the juggler homepage at [http://localhost:8000](http://localhost:8000), you can see the list of live web-app instances you have. Upon clicking on one of them, for example the one you started before, you'll be brough to the same address and see again your reserved instance. 

Reserved instances are alive for a predefined amount of time. If you try to open a reserved instance after that, the link will return "502 Bad Gateway". Luckily you can start from scratch again and spin a new one!

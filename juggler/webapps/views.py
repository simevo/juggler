import os
import time
import uuid
from datetime import datetime, timedelta

import pytz
import yaml
from django import template
from django.shortcuts import render
from django.template import Template
from django.views.generic import TemplateView
from kubernetes import client, config, utils
from oauth2_provider.models import Application, Grant
from oauthlib.common import generate_token

from config.settings.base import OIDC_RSA_PUBLIC_KEY, env
from juggler.users.models import User

from .models import Instance, Status, Userapp, Webapp

config.load_kube_config()
k8s_client = client.ApiClient()
core_v1_api = client.CoreV1Api()
apps_v1_api = client.AppsV1Api()
delete_apps_v1_api = client.V1DeleteOptions()


def create_deployment(api, deployment):
    # Create deployement
    api.create_namespaced_deployment(body=deployment, namespace="default")


def delete_deployment(api, DEPLOYMENT_NAME):
    # Delete deployment
    api.delete_namespaced_deployment(
        name=DEPLOYMENT_NAME,
        namespace="default",
        body=client.V1DeleteOptions(
            propagation_policy="Foreground", grace_period_seconds=5
        ),
    )


def createnginxfile(instance_proxy, instance_id, minikube_ip, instance_port):
    proxy_template_1 = Template(instance_proxy)
    nginx_text = proxy_template_1.render(
        template.Context(
            {
                "random_app_id": instance_id,
                "minikube_ip": minikube_ip,
                "nodeport": instance_port,
            }
        )
    )
    with open("webapps/" + instance_id, "w") as f:
        f.write(nginx_text)


def deletenginxfile(instance_id):
    os.remove("webapps/" + instance_id)


class IndexPageView(TemplateView):

    template_name = "pages/home.html"

    def get(self, request):
        public_app_list = Webapp.objects.filter(public_boolean=True)
        reserved_userapps = Userapp.objects.filter(user_id=request.user.id)
        reserved_app_list = []
        for reserved_userapp in reserved_userapps:
            reserved_app_list.append(Webapp.objects.get(id=reserved_userapp.webapp_id))

        instance_list = Instance.objects.filter(
            user_id=request.user.id, status_id="ALIVE"
        )
        undo_list = Instance.objects.filter(user_id=request.user.id, status_id="DEAD")
        data = {
            "public_app_list": public_app_list,
            "reserved_app_list": reserved_app_list,
            "instance_list": instance_list,
            "undo_list": undo_list,
        }
        return render(request, "pages/home.html", data)


class SpinnerView(TemplateView):

    template_name = "pages/spinner.html"

    def get(self, request, pk):
        app_id = pk
        requested_app = Webapp.objects.all().get(id=app_id)
        app_template = requested_app.template
        proxy_template = requested_app.proxy_template
        user_id = request.user.id

        # Configs can be set in Configuration class directly or using helper utility
        config.load_kube_config()
        k8s_client = client.ApiClient()

        random_app_id = str(uuid.uuid4())
        i = 30000
        while i < 32768:
            if Instance.objects.all().filter(nodeport=i):
                i += 1
            else:
                port = i
                break
        if i == 32768:
            print("NodePorts are Full!!! You have to delete some instances!!!")
        else:
            nodeport = str(port)
        app_template1 = Template(app_template)
        server_address = env("DJANGO_ALLOWED_HOSTS", default="http://localhost")
        result = app_template1.render(
            template.Context(
                {
                    "webapp_name": requested_app.name,
                    "webapp_id": random_app_id,
                    "nodeport": nodeport,
                    "public_key": OIDC_RSA_PUBLIC_KEY,
                    "server_address": server_address,
                }
            )
        )
        user_webapp_name = requested_app.name + "-" + random_app_id
        path = "juggler/media/deployments"
        if os.path.isdir(path):
            yaml_file = path + "/deployment" + random_app_id + ".yaml"
        else:
            os.mkdir(os.path.join("juggler/media", "deployments"))
            yaml_file = path + "/deployment" + random_app_id + ".yaml"
        with open(yaml_file, "w") as fout:
            fout.write(result)

        ip = env("CLUSTER_IP")
        utils.create_from_yaml(k8s_client, yaml_file)
        createnginxfile(proxy_template, random_app_id, ip, nodeport)

        # os.remove(yaml_file)

        url = "/" + random_app_id + "/"

        user = User.objects.all().get(id=user_id)

        curr_time = datetime.utcnow().replace(tzinfo=pytz.utc)

        valid_time = requested_app.duration_hour
        valid_until = curr_time + timedelta(hours=valid_time)

        status_alive = Status.objects.all().get(id="ALIVE")
        Instance.objects.create(
            id=random_app_id,
            user=user,
            webapp=requested_app,
            status=status_alive,
            valid_until=valid_until,
            ip=ip,
            nodeport=nodeport,
            appname=user_webapp_name,
        )
        Application.objects.create(
            name=user_webapp_name,
            user=user,
            client_id=random_app_id,
            authorization_grant_type=Application.GRANT_AUTHORIZATION_CODE,
            client_type=Application.CLIENT_PUBLIC,
            skip_authorization=True,
            redirect_uris=url,
            algorithm=Application.RS256_ALGORITHM,
        )
        curr_application = Application.objects.all().get(name=user_webapp_name)
        tok = generate_token()
        Grant.objects.create(
            code=tok,
            user=user,
            application=curr_application,
            redirect_uri=url,
            claims={},
            expires=curr_time + timedelta(hours=10),
            scope="openid",
        )
        data = {
            "url": url,
            "app_id": random_app_id,
            "client_id": curr_application.client_id,
            "client_secret": curr_application.client_secret,
            "code": tok,
        }

        return render(request, "pages/spinner.html", data)


class DeleteView(TemplateView):
    template_name = "pages/home.html"

    def get(self, request, pk):
        app_id = pk
        requested_app = Instance.objects.all().get(id=app_id)
        data = {"pk": requested_app.id}
        requested_app.status = Status.objects.all().get(id="DEAD")
        delete_deployment(apps_v1_api, requested_app.appname)
        time.sleep(5)
        requested_app.save()
        return render(request, "pages/delete_view.html", data)


class CompletelyDeleteView(TemplateView):
    template_name = "pages/home.html"

    def get(self, request, pk):
        app_id = pk
        requested_app = Instance.objects.all().get(id=app_id)
        data = {"id": requested_app.id}
        requested_app.delete()
        core_v1_api.delete_namespaced_service(
            requested_app.appname, namespace="default", body=delete_apps_v1_api
        )
        deletenginxfile(app_id)
        return render(request, "pages/completely_delete_view.html", data)


class RestoreView(TemplateView):
    template_name = "pages/home.html"

    def get(self, request, pk):
        app_id = pk
        requested_app = Instance.objects.all().get(id=app_id)
        requested_app.status = Status.objects.all().get(id="ALIVE")
        requested_app.save()
        app_template = Webapp.objects.all().get(id=requested_app.webapp_id).template
        app_name = Webapp.objects.all().get(id=requested_app.webapp_id).name
        url = "/" + app_id + "/"
        app_template_1 = app_template.split("---")[1]
        app_template1 = Template(app_template_1)
        result = app_template1.render(
            template.Context({"webapp_name": app_name, "webapp_id": app_id})
        )
        print(result)
        result_1 = yaml.load(result, Loader=yaml.FullLoader)
        create_deployment(apps_v1_api, result_1)
        data = {"id": requested_app.id, "appname": requested_app.appname, "url": url}
        return render(request, "pages/restore.html", data)

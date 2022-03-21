import os
import uuid
from datetime import datetime, timedelta

import yaml
from django.shortcuts import render
from django.views.generic import TemplateView
from kubernetes import client, config, utils

from config.settings.base import env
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


def createnginxfile(instance_id, instance_port):
    nginx_text = "location /" + instance_id + "/ {\nproxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;\nproxy_set_header Host $host;\nproxy_pass http://" + env("MINIKUBE_IP") + ":" + instance_port + "/;\nproxy_redirect default;\n}"
    with open("webapps/"+instance_id, "w") as f:
        f.write(nginx_text)


def deletenginxfile(instance_id):
    os.remove("webapps/"+instance_id)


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
        user_id = request.user.id

        # Configs can be set in Configuration class directly or using helper utility
        config.load_kube_config()
        k8s_client = client.ApiClient()
        arr = []

        content = yaml.load_all(app_template, Loader=yaml.FullLoader)
        random_app_id = str(uuid.uuid4())
        for doc in content:
            if doc["kind"] == "Service":
                i = 30000
                while i < 32768:
                    if Instance.objects.all().filter(nodeport=i):
                        i += 1
                    else:
                        doc["spec"]["ports"][0]["nodePort"] = i
                        break
                if i == 32768:
                    print("NodePorts are Full!!! You have to delete some instances!!!")
                else:
                    nodeport = str(doc["spec"]["ports"][0]["nodePort"])
                doc["metadata"]["name"] = doc["metadata"]["name"] + "-" + random_app_id
                user_webapp_name = doc["metadata"]["name"]
                doc["metadata"]["labels"]["app"] = doc["metadata"]["labels"]["app"] + "-" + random_app_id
                doc["spec"]["selector"]["app"] = doc["spec"]["selector"]["app"] + "-" + random_app_id
            if doc["kind"] == "Deployment":
                doc["metadata"]["name"] = doc["metadata"]["name"] + "-" + random_app_id
                doc["metadata"]["labels"]["app"] = doc["metadata"]["labels"]["app"] + "-" + random_app_id
                doc["spec"]["selector"]["matchLabels"]["app"] = doc["spec"]["selector"]["matchLabels"]["app"] + "-" + random_app_id
                doc["spec"]["template"]["metadata"]["labels"]["app"] = doc["spec"]["template"]["metadata"]["labels"]["app"] + "-" + random_app_id
                doc["spec"]["template"]["spec"]["containers"][0]["name"] = doc["spec"]["template"]["spec"]["containers"][0]["name"] + "-" + random_app_id
            arr.append(doc)
        path = "juggler/media/deployments"
        if os.path.isdir(path):
            yaml_file = path + "/deployment.yaml" + random_app_id
        else:
            os.mkdir(os.path.join("juggler/media", "deployments"))
            yaml_file = path + "/deployment.yaml" + random_app_id
        with open(yaml_file, "w") as fout:
            yaml.dump_all(arr, fout)

        utils.create_from_yaml(k8s_client, yaml_file)
        createnginxfile(random_app_id, nodeport)

        os.remove(yaml_file)

        ip = env("MINIKUBE_IP")
        url = "http://localhost:8000/" + random_app_id + "/"
        data = {"app_id": app_id, "app_template": app_template, "url": url}

        user = User.objects.all().get(id=user_id)

        curr_time = datetime.now()
        valid_time = requested_app.duration_hour
        valid_until = curr_time + timedelta(hours=valid_time)

        status_alive = Status.objects.all().get(id="ALIVE")
        selector = requested_app.selector
        Instance.objects.create(
            id=random_app_id,
            user=user,
            webapp=requested_app,
            status=status_alive,
            valid_until=valid_until,
            ip=ip,
            nodeport=nodeport,
            appname=user_webapp_name,
            selector=selector,
        )

        return render(request, "pages/spinner.html", data)


class DeleteView(TemplateView):
    template_name = "pages/home.html"

    def get(self, request, pk):
        app_id = pk
        requested_app = Instance.objects.all().get(id=app_id)
        data = {"pk": requested_app.id}
        requested_app.status = Status.objects.all().get(id="DEAD")
        requested_app.save()
        delete_deployment(apps_v1_api, requested_app.appname)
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
        url = "http://localhost:8000/" + app_id + "/"

        content = yaml.load_all(app_template, Loader=yaml.FullLoader)
        txt = ["", ""]
        i = 0
        for doc in content:
            txt[i] = doc
            i += 1
        txt[1]["metadata"]["name"] = txt[1]["metadata"]["name"] + "-" + app_id
        txt[1]["metadata"]["labels"]["app"] = txt[1]["metadata"]["labels"]["app"] + "-" + app_id
        txt[1]["spec"]["selector"]["matchLabels"]["app"] = txt[1]["spec"]["selector"]["matchLabels"]["app"] + "-" + app_id
        txt[1]["spec"]["template"]["metadata"]["labels"]["app"] = txt[1]["spec"]["template"]["metadata"]["labels"]["app"] + "-" + app_id
        txt[1]["spec"]["template"]["spec"]["containers"][0]["name"] = txt[1]["spec"]["template"]["spec"]["containers"][0]["name"] + "-" + app_id
        create_deployment(apps_v1_api, txt[1])
        data = {"id": requested_app.id, "appname": requested_app.appname, "url": url}
        return render(request, "pages/restore.html", data)

import os
from datetime import datetime

from kubernetes import client, config

from juggler.webapps.models import Instance

# import uuid


config.load_kube_config()
k8s_client = client.ApiClient()
core_v1_api = client.CoreV1Api()
apps_v1_api = client.AppsV1Api()
delete_apps_v1_api = client.V1DeleteOptions()


def delete_deployment(api, DEPLOYMENT_NAME):
    # Delete deployment
    api.delete_namespaced_deployment(
        name=DEPLOYMENT_NAME,
        namespace="default",
        body=client.V1DeleteOptions(
            propagation_policy="Foreground", grace_period_seconds=5
        ),
    )


def deletenginxfile(instance_id):
    try:
        os.remove("webapps/" + instance_id)
    except Exception:
        print(instance_id + " file doesn't exist")


def auto_delete():
    print("loading scheduled job...")
    instances = Instance.objects.all()
    # if instances is not None:
    for instance in instances:
        if datetime.timestamp(instance.valid_until) <= datetime.timestamp(
            datetime.now()
        ):
            try:
                deletenginxfile(instance.id)
            except Exception:
                print(instance.id + " file already deleted")
            try:
                delete_deployment(apps_v1_api, instance.appname)
            except Exception:
                print(instance.id + "deployment already deleted")
            try:
                core_v1_api.delete_namespaced_service(
                    instance.appname, namespace="default", body=delete_apps_v1_api
                )
            except Exception:
                print(instance.id + "service already deleted")
            instance.delete()
            print(instance.appname + " is deleted automatically")

from genericpath import exists
from django.shortcuts import render
from django.views.generic import TemplateView
from .models import Webapp, Userapp
from juggler.users.models import User
from os import path
import os
from kubernetes import client, config, utils
import subprocess
import yaml

# Create your views here.
class IndexPageView(TemplateView):
    
    template_name = 'pages/home.html'
    def get(self, request):
        app_list = Webapp.objects.all()
        data = {
        "app_list": app_list
        }
        return render(request, "pages/home.html", data)

class SpinnerView(TemplateView):
    def post(self, request):
        app_id = request.POST.get('mytextbox1')
        app_template = "juggler" + request.POST.get('mytextbox2')
        user_id = request.user.id

        # Configs can be set in Configuration class directly or using helper utility
        config.load_kube_config()
        v1 = client.CoreV1Api()
        k8s_client = client.ApiClient()
        arr = []
        with open(app_template, 'r') as fin:
            content = yaml.load_all(fin, Loader=yaml.FullLoader)
            for doc in content:
                doc['metadata']['name'] = doc['metadata']['name'] + '-' + str(user_id)
                user_webapp_name = doc['metadata']['name']
                arr.append(doc)
        yaml_file = app_template + str(user_id)
        with open(yaml_file, 'w') as fout:
            yaml.dump_all(arr, fout)
        try:
            utils.create_from_yaml(k8s_client, yaml_file)
        except:
            print("error")
        os.remove(yaml_file)

        cmd1 = subprocess.Popen("export NODE_PORT=$(kubectl get services/" + user_webapp_name + " -o go-template='{{(index .spec.ports 0).nodePort}}'); echo $NODE_PORT", shell=True, stdout=subprocess.PIPE)
        subprocess_return = cmd1.stdout.read()
        nodeport = str(subprocess_return)[2:-3]
        cmd2 = subprocess.Popen("minikube ip", shell=True, stdout=subprocess.PIPE)
        subprocess_return = cmd2.stdout.read()
        ip = str(subprocess_return)[2:-3]
        url = "http://" + ip + ":" + nodeport
        print(url)
        data = {
            "app_id": app_id,
            "app_template": app_template,
            "url": url
        }

        a1 = Webapp.objects.all().get(id=app_id)
        u1 = User.objects.all().get(id=user_id)
        if Userapp.objects.filter(user_id=user_id, webapp_id=app_id):
            print("you already deployed this app.")
        else:
            Userapp.objects.create(user=u1, webapp=a1, nodeport=nodeport, appname=user_webapp_name)

        # os.system("python -m asgiproxy http://192.168.59.103:31685/")
        # home_dir = os.system("kubectl apply -f "+yaml_file)
        # print(home_dir)
        # os.remove(yaml_file)
        # home_dir = os.system("kubectl delete deployment -l app=demo-react")
        # print("`kubectl delete deployment -l app=demo-react` ran with exit code %d" % home_dir)
        # home_dir = os.system("kubectl delete service -l app=demo-react")
        # print("`kubectl delete service -l app=demo-react` ran with exit code %d" % home_dir)

        return render(request, 'pages/spinner.html', data)
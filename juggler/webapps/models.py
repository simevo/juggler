import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _
from juggler.users.models import User

# Create your models here.
class Webapp(models.Model):
    # define department name and description columns, the id column will be added automatically.
    name = models.CharField(max_length=20)
    icon = models.FileField(upload_to ='icons/')
    url = models.FileField(upload_to ='docs/')
    duration = models.IntegerField()
    template = models.FileField(upload_to ='deployments/')
    public_boolean = models.BooleanField()
    selector = models.CharField(max_length=100)
    user_apps = models.ManyToManyField(User, through='Userapp')
    # this function will be invoked when this model object is foreign key of other model(for example Employee model.).
    def __str__(self):
        ret = self.name
        return ret
    class Meta:
        unique_together = ['name']

class Userapp(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    webapp = models.ForeignKey(Webapp, on_delete=models.CASCADE)
    nodeport = models.IntegerField()
    appname = models.TextField(max_length=100)
import uuid

from django.db import models

from juggler.users.models import User


class Webapp(models.Model):
    # define department name and description columns, the id column will be added automatically.
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=20)
    icon = models.FileField(upload_to="icons/")
    url = models.CharField(max_length=100)
    duration_hour = models.IntegerField()
    template = models.TextField()
    public_boolean = models.BooleanField()
    selector = models.CharField(max_length=100)
    proxy_template = models.TextField()
    user_apps = models.ManyToManyField(User, through="Instance")
    # this function will be invoked when this model object is foreign key of other model(for example Employee model.).

    def __str__(self):
        ret = self.name
        return ret

    class Meta:
        unique_together = ["name"]


class Userapp(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    webapp = models.ForeignKey(Webapp, on_delete=models.CASCADE)

    def __str__(self):
        ret = self.user.name + "<->" + self.webapp.name
        return ret

    class Meta:
        unique_together = ["user", "webapp"]


class Status(models.Model):
    id = models.CharField(max_length=20, primary_key=True)
    description = models.TextField()

    def __str__(self):
        ret = self.id
        return ret


class Instance(models.Model):
    id = models.CharField(primary_key=True, max_length=100)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    webapp = models.ForeignKey(Webapp, on_delete=models.CASCADE)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)
    valid_until = models.DateTimeField()
    ip = models.CharField(max_length=20)
    nodeport = models.IntegerField()
    appname = models.TextField(max_length=100)
    selector = models.CharField(max_length=100)

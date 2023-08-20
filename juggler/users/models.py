from django.contrib.auth.models import AbstractUser
from django.db.models import CharField
from django.urls import reverse
from django.utils.translation import gettext_lazy as _


def django_sub_dict(obj):
    allowed_fields = obj.allowed_fields()
    sub_dict = {}
    for field in obj._meta.fields:
        if field.name in allowed_fields:
            if field.is_relation:
                sub_dict[field.name] = django_sub_dict(getattr(obj, field.name))
            else:
                sub_dict[field.name] = getattr(obj, field.name)
    return sub_dict


class User(AbstractUser):
    """
    Default custom user model for Juggler.
    If adding fields that need to be filled at user signup,
    check forms.SignupForm and forms.SocialSignupForms accordingly.
    """

    #: First and last name do not cover name patterns around the globe
    name = CharField(_("Name of User"), blank=True, max_length=255)
    first_name = None  # type: ignore
    last_name = None  # type: ignore

    def get_absolute_url(self):
        """Get url for user's detail view.

        Returns:
            str: URL for user detail.

        """
        return reverse("users:detail", kwargs={"username": self.username})

    def allowed_fields(self):
        return [
            "id",
            "username",
            "email",
        ]

    def natural_key(self):
        return django_sub_dict(self)

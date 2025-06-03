import contextlib

from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class WebappsConfig(AppConfig):
    name = "juggler.webapps"
    verbose_name = _("Webapps")

    def ready(self):
        from scheduler import updater

        updater.start()
        with contextlib.suppress(ImportError):
            import juggler.webapps.signals  # noqa: F401

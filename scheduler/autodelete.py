import datetime
import logging

from juggler.webapps.models import Instance
from scheduler import helpers

logger = logging.getLogger(__name__)


def auto_delete():
    logger.info("loading scheduled job...")
    instances = Instance.objects.exclude(status_id="DEAD")
    for instance in instances:
        if datetime.datetime.timestamp(
            instance.valid_until,
        ) <= datetime.datetime.timestamp(
            datetime.datetime.now(datetime.UTC),
        ):
            helpers.delete_nginx_file(instance.id)
            helpers.delete_deployment(instance.appname)
            helpers.delete_service(instance.appname)
            instance.status = helpers.get_status("DEAD")
            instance.save()
            msg = f"{instance.appname} has been deleted automatically"
            logger.info(msg)
    helpers.detect_status()

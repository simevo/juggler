#!/bin/bash
###########

sh -c "/usr/local/bin/nginxReloader.sh &"
exec "$@"
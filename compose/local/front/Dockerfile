FROM nginx:latest

COPY ./compose/local/front/docker-entrypoint.sh /docker-entrypoint.d/40-watch-webapps.sh
COPY ./compose/local/front/nginxReloader.sh /usr/local/bin/nginxReloader.sh

RUN chmod +x /docker-entrypoint.d/40-watch-webapps.sh
RUN chmod +x /usr/local/bin/nginxReloader.sh

RUN apt-get update && apt-get install -y --no-install-recommends apt-utils
RUN apt-get install inotify-tools -y

ENTRYPOINT [ "/docker-entrypoint.d/40-watch-webapps.sh" ]
CMD ["nginx", "-g", "daemon off;"]
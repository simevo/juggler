FROM nginx:1.19

COPY ./compose/local/front/docker-entrypoint.sh /docker-entrypoint.d/40-watch-webapps.sh
COPY ./compose/local/front/nginxReloader.sh /usr/local/bin/nginxReloader.sh

RUN chmod +x /docker-entrypoint.d/40-watch-webapps.sh \
 && chmod +x /usr/local/bin/nginxReloader.sh

RUN apt-get update && apt-get install -y --no-install-recommends apt-utils \
 && apt-get install -y --no-install-recommends inotify-tools -y \
 && apt-get clean \
 && rm -rf /var/lib/apt/lists/*

ENTRYPOINT [ "/docker-entrypoint.d/40-watch-webapps.sh" ]
CMD ["nginx", "-g", "daemon off;"]

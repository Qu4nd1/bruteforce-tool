FROM nginx:alpine
ARG TEST_USER=admin
ARG TEST_PASSWORD=password
COPY default.conf /etc/nginx/conf.d/default.conf
RUN apk add --no-cache apache2-utils \
 && htpasswd -bc /etc/nginx/.htpasswd ${TEST_USER} ${TEST_PASSWORD}
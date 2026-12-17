FROM alpine:latest

# Identifiants de test, surchargés au build via --build-arg (défaut = admin/password)
ARG TEST_USER=admin
ARG TEST_PASSWORD=password

RUN apk add --no-cache vsftpd \
 && adduser -D ${TEST_USER} \
 && echo "${TEST_USER}:${TEST_PASSWORD}" | chpasswd \
 && mkdir -p /var/run/vsftpd/empty
COPY vsftpd.conf /etc/vsftpd/vsftpd.conf
EXPOSE 21
CMD ["vsftpd", "/etc/vsftpd/vsftpd.conf"]
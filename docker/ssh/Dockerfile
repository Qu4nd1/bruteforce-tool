FROM alpine:latest

# Identifiants de test, surchargés au build via --build-arg (défaut = admin/password)
ARG TEST_USER=admin
ARG TEST_PASSWORD=password

RUN apk add --no-cache openssh && ssh-keygen -A
RUN adduser -D ${TEST_USER} && echo "${TEST_USER}:${TEST_PASSWORD}" | chpasswd
RUN sed -i 's/^#*PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config
EXPOSE 22
CMD ["/usr/sbin/sshd", "-D", "-e"]
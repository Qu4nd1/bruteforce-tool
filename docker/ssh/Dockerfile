FROM alpine:latest
RUN apk add --no-cache openssh && ssh-keygen -A 
RUN adduser -D admin && echo "admin:password" | chpasswd
RUN sed -i 's/^#*PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config
EXPOSE 22
CMD ["/usr/sbin/sshd", "-D", "-e"]
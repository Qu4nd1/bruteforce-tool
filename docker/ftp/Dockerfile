FROM alpine:latest
RUN apk add --no-cache vsftpd && adduser -D admin && echo "admin:password" | chpasswd && mkdir -p /var/run/vsftpd/empty
COPY vsftpd.conf /etc/vsftpd/vsftpd.conf
CMD ["vsftpd", "/etc/vsftpd/vsftpd.conf"]
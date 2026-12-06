FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends \
    openssh-server iproute2 iptables iputils-ping net-tools tcpdump python3 && \
    mkdir -p /var/run/sshd && \
    useradd -m -s /bin/bash otadmin && \
    echo "otadmin:otadmin123" | chpasswd && \
    echo "root:root123" | chpasswd && \
    sed -i 's/#PermitRootLogin prohibit-password/PermitRootLogin yes/' /etc/ssh/sshd_config && \
    sed -i 's/#PasswordAuthentication yes/PasswordAuthentication yes/' /etc/ssh/sshd_config && \
    chmod 644 /etc/shadow && \
    apt-get clean && rm -rf /var/lib/apt/lists/*
EXPOSE 22
CMD ["/usr/sbin/sshd", "-D"]

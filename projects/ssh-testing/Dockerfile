FROM ubuntu:22.04

RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y openssh-server sudo && \
    mkdir -p /var/run/sshd && \
    echo 'PermitRootLogin yes' >> /etc/ssh/sshd_config && \
    echo 'PasswordAuthentication yes' >> /etc/ssh/sshd_config && \
    useradd -m -s /bin/bash user2 && \
    echo 'user2:password123' | chpasswd && \
    usermod -aG sudo user2 && \
    echo 'user2 ALL=(ALL) NOPASSWD: ALL' >> /etc/sudoers && \
    ssh-keygen -A -q -N '' && \
    rm -rf /var/lib/apt/lists/*

EXPOSE 22

CMD ["/usr/sbin/sshd", "-D"]





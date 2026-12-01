---
title: "Guided Practice: Install Docker Engine"
---
# Guided Practice: Install Docker Engine

Work in the playground terminal. It is a shell inside an Ubuntu 24.04 virtual machine, logged in as `student`, who may use `sudo`. Nothing here is graded, and you can break and retry as often as you like.

## Starting state

Docker is not installed. Check it:

```sh
command -v docker || echo 'docker is not installed'
. /etc/os-release && echo "$PRETTY_NAME"
```

## Suggested exercises

1. Follow **Install Docker Engine On Ubuntu** step by step. Before the install, run `apt list --all-versions docker-ce` and pick the version string from it.
2. Run `docker version` before you join the `docker` group, and read the `permission denied` error. Then join the group, run `newgrp docker`, and try again.
3. Compare `docker --version` with `docker version`, then stop the service with `sudo systemctl stop docker docker.socket` and run both again. Start it with `sudo systemctl start docker`.
4. Run `docker run hello-world` twice and compare the output. Then run it with `--name`, try the same name again, and read the error.
5. List the containers with `docker ps` and `docker ps -a`, then remove them with `docker rm`.

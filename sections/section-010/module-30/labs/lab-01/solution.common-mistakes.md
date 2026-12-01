---
title: Common Mistakes
order: 2
summary: What the checks reject and how to fix it.
---

# Common Mistakes

**`apt install docker.io`.** This installs Ubuntu's package. The check `engine-installed` looks for the package `docker-ce` from `download.docker.com` and fails. Remove `docker.io` and follow the steps with Docker's repository.

**The convenience script.** `get.docker.com` installs the newest version, not the one the task asks for, and the course teaches the repository steps. Use the apt repository with `VERSION_STRING`.

**`sudo usermod -G docker student`.** Without `-a`, `student` loses the `sudo` group. Always use `-aG`. If it already happened, fix it from a root shell with `usermod -aG sudo student`.

**`docker` still says `permission denied` after `usermod`.** The shell was opened before the change. Run `newgrp docker`, or log out and in again. The check `docker-group` starts a fresh login for `student`, so it passes either way once the group is set.

**Running hello-world with `sudo`.** The container still counts, but the task wants `student` to run it. If you started it as root with another name, run it again as `student` with `--name hello-136-0301`.

**The name is already in use.** A second `docker run --name hello-136-0301` fails with `Conflict. The container name "/hello-136-0301" is already in use`. The first container already counts; you do not need a second one.

**`docker --version` in the version file.** It prints `Docker version 29.10.1, build c48360f`, the client line. The check wants only the server version number, which `docker version --format '{{.Server.Version}}'` prints.

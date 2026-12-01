# Install Docker Engine And Run Hello World

You are logged in to a fresh Ubuntu 24.04 machine as `student`, who may use `sudo`. Docker is not installed.

1. Install Docker Engine version `5:29.10.1-1~ubuntu.24.04~noble` (`docker-ce` and `docker-ce-cli`) with `containerd.io` from Docker's apt repository at `download.docker.com`. The `docker` service must run and start at boot.
2. Let `student` run `docker` without `sudo`.
3. As `student`, run the image `hello-world` in a container named `hello-136-0301`.
4. Write the version of the running Docker Engine server, as printed by Docker, to `/home/student/engine-version-136-0301.txt`.

You are done when `docker ps -a` run by `student` without `sudo` shows `hello-136-0301` as `Exited (0)`, and the file holds only the version number.

Do not install Ubuntu's `docker.io` package and do not remove the container.

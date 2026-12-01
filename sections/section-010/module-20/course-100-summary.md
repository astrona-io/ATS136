# Summary

Docker is a set of parts with clear jobs. The Docker CLI, the `docker` command, is the client: it turns your command into a request and prints the answer. Docker Engine is the server. Its daemon, `dockerd`, runs in the background as the `docker` service, listens on the Docker socket `/var/run/docker.sock`, and does the real work: it pulls and stores images, creates containers, and sets up their networks, storage and logs.

Underneath, `dockerd` hands each container to containerd, a container runtime from the Cloud Native Computing Foundation (CNCF). containerd calls runc, which asks the Linux kernel for the namespaces and the control group and starts the container's main process. Docker Desktop packs all of this, with a small Linux virtual machine and a graphical window, for macOS and Windows. On a Linux server you install Docker Engine and the CLI as packages instead.

A registry stores images. Docker Hub is the public registry of Docker, Inc., and it is the default when an image name has no registry in front of it. When you run `docker run hello-world`, the CLI sends the request, `dockerd` pulls the image if it is missing, containerd and runc start the process, and `dockerd` streams the output back to the CLI.

Key facts to remember:

- `docker version` prints a client block and a server block; the server block appears only when `dockerd` answers.
- Only `root` and members of the `docker` group can open the Docker socket, and both control the machine.
- The first run of an image pulls it; later runs use the local copy.
- A container stops when its main program ends and stays as "Exited" until removed.

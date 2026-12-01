# The Parts Of Docker

Docker is a set of programs that work together. Each one has a clear job. This part introduces them one by one, from the command you type to the place where images are stored.

## The Docker CLI: the command you type

The Docker CLI (command-line interface) is the `docker` program. When you type `docker run` or `docker ps`, you start this program. It does not run containers itself. It turns your command into a request, sends the request to Docker Engine, and prints the answer.

Because the CLI only sends requests, it is called the Docker client. It can even talk to a Docker Engine on another machine.

## Docker Engine: the daemon that does the work

Docker Engine is the server side of Docker. Its main program is `dockerd`, the Docker daemon. A daemon is a program that runs in the background, without a terminal, and waits for requests. On a Linux machine, the operating system's service manager, systemd, starts `dockerd` at boot as the `docker` service.

`dockerd` does the real work. It pulls images from registries, stores them on disk, creates containers, sets up their networks and storage, and collects their logs. It listens for requests on the Docker socket, the file `/var/run/docker.sock`. A socket is a special file that two programs on the same machine use to talk to each other.

## containerd and runc: the parts underneath

`dockerd` does not start container processes by hand. It hands that job to containerd, a container runtime. containerd manages the life of containers on the machine: it unpacks image files and starts and stops containers. It is a separate project of the Cloud Native Computing Foundation (CNCF), and Kubernetes uses it too.

To start one container, containerd calls runc. runc is a small program that asks the Linux kernel for the namespaces and the control group of the container and then starts its main process. When the container is running, runc exits.

You rarely use containerd or runc directly. It helps to know they exist, because their names appear in `docker version`, `docker info` and in error messages.

## Docker Desktop: Docker on macOS and Windows

Docker Engine needs a Linux kernel. Docker Desktop is an application for macOS, Windows and Linux desktops that brings everything together: it runs a small Linux virtual machine, starts Docker Engine inside it, installs the Docker CLI on your computer, and adds a graphical window. Docker Desktop has its own license terms; large companies need a paid subscription to use it.

On a Linux server, you do not need Docker Desktop. You install Docker Engine and the Docker CLI as normal packages. That is what this course does: every lab runs Docker Engine on an Ubuntu Linux machine.

## Registries and Docker Hub: where images live

A registry is a server that stores images and hands them out. You pull an image from a registry to run it, and you push your own image to a registry to share it. Docker Hub (`hub.docker.com`) is the public registry run by Docker, Inc. It holds the official images, such as `nginx`, `python` and `postgres`. When an image name has no registry in front of it, Docker uses Docker Hub.

Docker Hub is not the only registry. Many companies run their own, and cloud providers offer registries too. All of them speak the same protocol, so the Docker CLI works with every one of them.

![Diagram: the Docker CLI sends a request over the Docker socket to dockerd; dockerd pulls images from a registry such as Docker Hub and asks containerd to run the container; containerd uses runc to start the process](images/docker-parts.svg)

The drawing shows the parts and how they talk. The CLI only talks to `dockerd`. `dockerd` talks to the registry and to containerd, and containerd uses runc to start each container.

You now know the parts of Docker and the job of each one. The question still open is the order in which they work when you run a container.

## Common pitfalls

> [!WARNING]
> - "Cannot connect to the Docker daemon" is an error from the CLI. It means `dockerd` is not running, or the CLI cannot open the Docker socket. The CLI itself works.
> - Docker Desktop and Docker Engine are not the same thing. Docker Desktop contains Docker Engine, inside a virtual machine.
> - An image name without a registry, such as `nginx`, always means Docker Hub.

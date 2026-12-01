# From docker run To A Running Container

The parts of Docker make more sense when you watch them work together. This part follows one command, `docker run hello-world`, from your terminal to a running container and back. Each step names the part that does it.

## The client and the server

Docker uses a client and server model. The Docker CLI is the client, and Docker Engine (`dockerd`) is the server. The two talk through an Application Programming Interface (API): a set of requests the server understands, sent over HTTP. On one machine, the requests travel through the Docker socket, `/var/run/docker.sock`.

You can see the two sides with `docker version`. It prints one block for the client and one for the server. Here is the output on an Ubuntu machine with Docker Engine 29.10.1 (it was shortened to the main lines):

```sh
docker version
```

```text
Client: Docker Engine - Community
 Version:           29.10.1
 API version:       1.57
 OS/Arch:           linux/arm64
 Context:           default

Server: Docker Engine - Community
 Engine:
  Version:          29.10.1
  API version:      1.57 (minimum version 1.40)
 containerd:
  Version:          v2.4.2
 runc:
  Version:          1.5.3
```

The client block comes from the `docker` program. The server block is the answer from `dockerd`, and it also lists the containerd and runc versions that the server uses. If `dockerd` does not run, the client block still appears, followed by an error.

The CLI finds the server through its context. A context names the Docker Engine the CLI talks to. `docker context ls` lists them:

```sh
docker context ls
```

```text
NAME        DESCRIPTION                               DOCKER ENDPOINT               ERROR
default *   Current DOCKER_HOST based configuration   unix:///var/run/docker.sock   
```

The `default` context, marked with `*`, sends requests to the local Docker socket.

## The steps of docker run

When you type `docker run hello-world`, these steps happen in order:

1. **The Docker CLI** sends a "create and start a container from `hello-world`" request to `dockerd` through the Docker socket.
2. **dockerd** looks for the image `hello-world:latest` on the local disk. The first time, it is not there.
3. **dockerd** pulls the image from Docker Hub, because the name has no registry in front of it.
4. **dockerd** creates the container and asks **containerd** to run it.
5. **containerd** prepares the files and calls **runc**, which asks the Linux kernel for the namespaces and the cgroup and starts the `/hello` program.
6. **dockerd** collects the output of the program and streams it back to the **CLI**, which prints it in your terminal.
7. The program ends, so the container stops. It stays on disk with the status "Exited" until you remove it.

![Diagram: the numbered steps of docker run hello-world between the CLI, dockerd, Docker Hub, containerd, runc and the kernel](images/docker-run-steps.svg)

The `hello-world` image prints a list of these steps itself, in short form. You will see it when you install Docker Engine.

## Why the split matters

The split into client and server has practical results. The server runs as `root` and owns all containers on the machine, so anyone who can send requests to the Docker socket controls the machine. On Linux, only `root` and members of the `docker` group may open the socket. That is why a normal user gets "permission denied" until an administrator adds them to that group.

The split also helps when something fails. An error before step 2 is a problem between the CLI and the server: the server is down or the socket is closed to you. An error in step 3 is a problem with the registry or the network. An error in step 5 is a problem with the container itself, for example a program that does not exist in the image.

You now know the path of one command through Docker, and which part does each step. With that picture in mind, the error messages of the next modules become much easier to read.

## Common pitfalls

> [!WARNING]
> - The first `docker run` of an image is slow because `dockerd` pulls the image. Later runs use the local copy.
> - Members of the `docker` group control Docker Engine, which runs as `root`. Add only trusted users to it.
> - A container that has printed its output and stopped is not an error. It stays in the "Exited" state until you remove it.

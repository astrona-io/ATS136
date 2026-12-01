# Your First Container: hello-world

The `hello-world` image is the smallest useful test of an installation. It holds one tiny program that prints a message and exits. This part runs it in a named container and reads its output line by line.

## Run hello-world with a name

Every container gets a name. Without `--name`, Docker picks a random one made of two words, such as `quirky_turing`. A fixed name is easier to find later:

```sh
docker run --name hello-136-0301 hello-world
```

The first time, the image is not on the machine yet, so Docker pulls it before it runs:

```text
Unable to find image 'hello-world:latest' locally
latest: Pulling from library/hello-world
58dee6a49ef1: Pull complete
Digest: sha256:1e4c05b897a751332ce85c7e9449da2d93514ea2dea6dbb0e2753c9e949b2bfa
Status: Downloaded newer image for hello-world:latest

Hello from Docker!
This message shows that your installation appears to be working correctly.

To generate this message, Docker took the following steps:
 1. The Docker client contacted the Docker daemon.
 2. The Docker daemon pulled the "hello-world" image from the Docker Hub.
    (arm64v8)
 3. The Docker daemon created a new container from that image which runs the
    executable that produces the output you are currently reading.
 4. The Docker daemon streamed that output to the Docker client, which sent it
    to your terminal.

To try something more ambitious, you can run an Ubuntu container with:
 $ docker run -it ubuntu bash

Share images, automate workflows, and more with a free Docker ID:
 https://hub.docker.com/

For more examples and ideas, visit:
 https://docs.docker.com/get-started/
```

When the image is already on the machine, the pull lines at the top are missing.

## Read the output

The first block comes from `dockerd`. `hello-world` had no tag, so Docker used the tag `latest`. `library/hello-world` is the full name of an official image on Docker Hub. The `Digest` line is the unique fingerprint of the image that was pulled. The next domain explains tags and digests in depth.

The rest comes from the program in the container. Its four numbered steps are the path you met in the previous module: the client contacted the daemon, the daemon pulled the image, created the container, and streamed the output back. `(arm64v8)` names the image variant for the processor; on a PC it says `(amd64)`.

## The container is still there

The program printed its message and ended, so the container stopped. It is not gone. `docker ps` lists only running containers; `docker ps -a` lists all of them:

```sh
docker ps -a
```

```text
CONTAINER ID   IMAGE         COMMAND    CREATED        STATUS                              PORTS     NAMES
7602543d5d87   hello-world   "/hello"   1 second ago   Exited (0) Less than a second ago             hello-136-0301
```

`STATUS` says `Exited (0)`: the program ended with exit code 0, which means success. `COMMAND` shows the program the container ran, `/hello`. The name you chose is in the `NAMES` column. The image is stored too; `docker image ls` lists it.

A second `docker run --name hello-136-0301 hello-world` fails, because the name is taken. Remove the old container first with `docker rm hello-136-0301`, or choose another name. The domain on running containers covers the life of a container in full.

You have now installed Docker Engine, checked it and run a first container. The lab that follows asks you to do all of it on a fresh machine.

## Common pitfalls

> [!WARNING]
> - `docker ps` shows nothing after `hello-world`. That is normal: the container has exited. Use `docker ps -a`.
> - Two containers cannot share a name. Remove the old one or choose another name.
> - `Exited (0)` is success. Any other number means the program failed.

# A Container Is An Isolated Process

The word "container" makes many people think of a box with its own computer inside. On a Linux machine, the truth is simpler. A container is a normal process, the same kind of thing as your shell or your text editor. The Linux kernel only gives that process its own view of the system. This part explains what that means and which kernel features do the work.

## A process with its own view

A process is a running program. Every process on Linux gets a number, the process ID (PID), and the kernel keeps a list of all of them. Normally a process can see the other processes, the whole file system, the network interfaces and the host name of the machine.

A container is a process that the kernel shows a smaller world. Inside the container, the process sees only its own files, its own network interface, its own host name and only its own processes. Outside the container, on the host, it is still a normal process in the normal process list.

Here is what that looks like on a Linux machine with Docker. This command starts a container from the small `alpine` image and runs the `ps` command in it, which lists processes:

```sh
docker run --rm alpine:3.24.4 ps
```

```text
PID   USER     TIME  COMMAND
    1 root      0:00 ps
```

Inside the container, `ps` sees one process: itself, with PID 1. The host runs many more processes, but the container cannot see them. You will run commands like this yourself once Docker is installed.

## Namespaces isolate, control groups limit

Two features of the Linux kernel make a container. They are part of Linux itself, not of Docker.

- **Namespaces** decide what a process can see. A PID namespace gives it its own process list. A network namespace gives it its own network interfaces and ports. A mount namespace gives it its own file system tree. A UTS namespace gives it its own host name.
- **Control groups (cgroups)** decide how much a process may use. A cgroup can cap the memory, the CPU time and the number of processes of a container.

The container engine asks the kernel to create these namespaces and cgroups, and then starts the program inside them. The files the process sees come from the image: the engine unpacks the image and makes it the root of the process's file system.

![Diagram: one Linux kernel runs host processes and two containers; each container is a process with its own namespaces, a cgroup limit and files from its image](images/container-is-a-process.svg)

The drawing shows one Linux kernel. The host processes and the processes of two containers all run on it. Each container has its own namespaces, a cgroup that limits it, and its own files from an image.

## One kernel for everyone

Because a container is a process, it uses the kernel of the host. It does not start a kernel of its own. You can see this with `uname -r`, which prints the kernel version. On the host and inside an `alpine` container, it prints the same line:

```sh
uname -r
docker run --rm alpine:3.24.4 uname -r
```

```text
7.1.4-200.fc44.aarch64
7.1.4-200.fc44.aarch64
```

The kernel version on your machine will be different, but the two lines always match. The container has Alpine Linux files, yet it runs on the host's kernel.

This has two results. First, a container starts in a fraction of a second, because nothing has to boot: the kernel only starts one more process. Second, a Linux container needs a Linux kernel. On macOS and Windows, Docker Desktop runs a small Linux virtual machine in the background, and the containers run inside it.

You now know that a container is an isolated process: namespaces limit what it sees, cgroups limit what it uses, and its files come from an image. The open question is how this compares with a virtual machine, which also isolates programs.

## Common pitfalls

> [!WARNING]
> - A container is not a virtual machine. It has no kernel of its own and does not boot an operating system.
> - Isolation is not perfect. All containers share the host kernel, so a bug in the kernel can affect all of them.
> - When the main process of a container ends, the container stops. A container lives only as long as its main process.

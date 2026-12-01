# Docker Desktop Or Docker Engine

Before you install anything, decide which product fits the machine. Docker offers two ways to get the same Docker Engine, and the right choice depends on the operating system and on who uses the machine.

## Docker Desktop

Docker Desktop is an application for macOS, Windows and Linux desktops. It installs the Docker CLI on your computer and runs Docker Engine inside a small Linux virtual machine that it manages for you. It also adds a graphical window to see containers and images, and it brings Docker Compose and Docker Buildx with it.

Docker Desktop is the usual choice on a laptop with macOS or Windows, because those systems have no Linux kernel for Docker Engine. Docker Desktop is free for personal use, education, and small companies. Larger companies need a paid subscription; the Docker Desktop license terms give the exact limits.

## Docker Engine

Docker Engine is the open-source server, `dockerd`, together with the Docker CLI and containerd. On Linux you install it as normal packages. There is no virtual machine and no graphical window: containers run straight on the host kernel.

Docker Engine is the choice for Linux servers, virtual machines in the cloud, and build machines. It is also what this course uses: every playground and lab is an Ubuntu 24.04 virtual machine where you work in a shell.

## How to install Docker Engine on Linux

Docker publishes Docker Engine for several Linux distributions. The recommended way is Docker's own package repository:

| Method | When to use it |
|---|---|
| Docker's apt repository | Normal choice. Updates come with `apt upgrade`. |
| Downloaded `.deb` files | Machines that cannot reach the repository. Updates are manual. |
| The convenience script from `get.docker.com` | Quick tests only. Docker does not recommend it for production. |

Ubuntu also ships its own package named `docker.io`. It is maintained by Ubuntu, not by Docker, and it is often older. Docker's install guide tells you to remove it, and other unofficial packages, before you install Docker Engine. This course always installs from Docker's apt repository.

You now know what to install on which machine. The next part installs Docker Engine on Ubuntu step by step.

## Common pitfalls

> [!WARNING]
> - `apt install docker.io` installs Ubuntu's package, not Docker Engine from Docker. Use Docker's repository and the package name `docker-ce`.
> - Docker Desktop and Docker Engine on one Linux machine use different contexts. Check `docker context ls` when containers seem to disappear.
> - The convenience script is not meant for production machines.

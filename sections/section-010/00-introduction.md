# Container Basics

You write a small program, and it runs well on your laptop. A colleague tries it on their computer, and it fails: a library is missing, the Python version is different, or a setting points to a folder that does not exist there. Containers were made to end this problem. A container carries the program together with everything it needs, so it runs the same way on every machine.

Docker is the tool that made containers easy to use. With one command, you download a ready-made package and start it as a container. Docker is not one program, though. It is a set of parts that work together, and it helps a lot to know which part does what before you use it.

In this section, you first learn what a container really is, and how it differs from a virtual machine. You then meet the parts of Docker. Finally, you install Docker Engine on a fresh Ubuntu machine and run your first container.

## What you will learn

The section moves from ideas to your first hands-on work:

- **What Is A Container?** Why "it works on my machine" happens, what a container is on a Linux machine, and when to choose a container or a virtual machine.
- **What Is Docker?** The Docker CLI, Docker Engine, containerd, Docker Desktop and Docker Hub, and the path of one command from your terminal to a running container.
- **Install Docker Engine And Run A First Container.** Install Docker Engine on Ubuntu from Docker's own package repository, let a normal user run `docker`, and run `hello-world`.

## How this section works

The first two modules teach ideas only. They have no playground and no lab, and each ends with a longer knowledge check.

The third module is hands-on. Its playground is a private Ubuntu 24.04 virtual machine without Docker, so you can follow the install yourself. A graded lab follows the last part: you install Docker Engine on a fresh machine and the platform checks the result.

## By the end of this section

You will be able to:

- explain what a container is, using the words process, image and isolation;
- compare a container with a virtual machine and choose the right one for a task;
- name the parts of Docker and say which part does each step of `docker run`;
- install Docker Engine on Ubuntu from Docker's apt repository and run `docker` without `sudo`;
- run `hello-world` and read the client and server versions with `docker version`.

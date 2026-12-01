# Install Docker Engine And Run A First Container

You know what a container is and which parts make up Docker. Now you install those parts. This module installs Docker Engine on an Ubuntu Linux machine from Docker's own package repository, lets a normal user run `docker` without `sudo`, and runs a first container.

## What you will learn

After this module, you can:

- choose between Docker Desktop and Docker Engine for a machine;
- install Docker Engine on Ubuntu from Docker's apt repository, with a pinned version;
- add a user to the `docker` group so they can run `docker` without `sudo`;
- check an installation with `docker version` and `docker info`;
- run `hello-world` in a named container and read what it prints.

## How the module is laid out

**Docker Desktop Or Docker Engine** helps you choose what to install. **Install Docker Engine On Ubuntu** walks through the official install steps one by one. **Check The Installation With docker version And docker info** shows how to tell that the install worked. **Your First Container: hello-world** runs a first container and explains each line it prints. After that part, a graded lab asks you to do the whole install on a fresh machine.

## Before you start

You need a shell on a Linux machine and basic shell skills: running a command, reading its output, and using `sudo`. The previous module introduced the Docker CLI, `dockerd` and the Docker socket; this module uses those names.

## Your playground

The playground is an Ubuntu 24.04 virtual machine without Docker. You are logged in as the user `student`, who may use `sudo`. Use it to follow the install steps of this module one by one. Nothing in the playground is graded.

<!-- astrona:playground -->

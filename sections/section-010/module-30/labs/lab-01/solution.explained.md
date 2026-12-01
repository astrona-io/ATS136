---
title: Why Each Step Works
order: 1
summary: What each install step changes on the machine, and why the order matters.
---

# Why Each Step Works

**Removing conflicting packages first.** Ubuntu's `docker.io` and the other listed packages install their own `dockerd`, `containerd` or `runc`. Docker's packages would fight with them over the same files and services. On a fresh machine the step changes nothing, but it is cheap and it makes the steps safe on any machine.

**The key before the source.** apt refuses packages from a repository it cannot verify. The `Signed-By:` line in `docker.sources` ties Docker's repository to the key in `/etc/apt/keyrings/docker.asc`, so that key is trusted for this repository only.

**`apt update` after the source.** apt reads package lists only when you run `apt update`. Without it, apt does not know `docker-ce` yet and reports that it cannot find the package.

**Pinning the version.** `docker-ce=$VERSION_STRING` installs exactly one version. Without a version, apt takes the newest one, which changes over time. The CLI gets the same version so the client and the server match.

**`systemctl enable --now docker`.** On Ubuntu the package already starts and enables the service. The command does both again, so the result is the same even on systems where the package does not.

**`usermod -aG` and `newgrp`.** The Docker socket belongs to the `docker` group. Membership is read when a shell starts, so a shell opened before the change does not have it. `newgrp docker` starts a new shell that does.

**`--name` on `docker run`.** The grader finds the container by its name. Without `--name`, Docker picks a random one.

**`--format '{{.Server.Version}}'`.** The template picks one field of the version data, so the file holds only `29.10.1` with no labels around it.

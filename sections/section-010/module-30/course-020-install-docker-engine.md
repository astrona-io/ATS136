# Install Docker Engine On Ubuntu

This part follows the official guide "Install Docker Engine on Ubuntu" from docs.docker.com. Each step has the command and a sentence on what it does. Work through them in the playground; the lab later asks for the same result on a fresh machine.

![Diagram: the install steps in order: remove conflicting packages, add Docker's GPG key and apt source, install the pinned packages, check the service, add the user to the docker group, run hello-world](images/install-steps.svg)

## Step 1: remove conflicting packages

Unofficial packages such as Ubuntu's `docker.io` or `podman-docker` conflict with Docker Engine. The guide removes them first. The command lists only those that are installed and removes them:

```sh
sudo apt remove $(dpkg --get-selections docker.io docker-compose docker-compose-v2 docker-doc docker-buildx podman-docker containerd runc | cut -f1)
```

On a fresh machine none of them is installed. `dpkg` then prints one line per missing package, such as `dpkg: no packages found matching docker-compose`, and `apt` has nothing to remove.

## Step 2: add Docker's apt repository

apt only trusts a repository when it has the repository's signing key. These commands install the tools needed to download the key, save Docker's GPG key in `/etc/apt/keyrings`, and make it readable for apt:

```sh
sudo apt update
sudo apt install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
```

Next, the repository itself goes into `/etc/apt/sources.list.d/docker.sources`. The two `$( ... )` parts fill in the Ubuntu release name (`noble` for 24.04) and the processor architecture (`amd64` or `arm64`):

```sh
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF
sudo apt update
```

After the last `apt update`, apt knows the Docker packages.

## Step 3: install a pinned version

You can install the latest version, or pin one version so every machine gets the same Engine. Pinning is the safer choice for servers and for this course. List the versions in the repository first:

```sh
apt list --all-versions docker-ce
```

```text
Listing...
docker-ce/noble 5:29.10.1-1~ubuntu.24.04~noble arm64
docker-ce/noble 5:29.10.0-1~ubuntu.24.04~noble arm64
docker-ce/noble 5:29.9.3-1~ubuntu.24.04~noble arm64
```

The list goes on with older versions; on a PC the last word is `amd64`. Install one version of the Engine and the CLI, together with containerd and the Buildx and Compose plugins:

```sh
VERSION_STRING=5:29.10.1-1~ubuntu.24.04~noble
sudo apt install docker-ce=$VERSION_STRING docker-ce-cli=$VERSION_STRING containerd.io docker-buildx-plugin docker-compose-plugin
```

The five packages are Docker Engine (`docker-ce`), the CLI (`docker-ce-cli`), containerd (`containerd.io`), and the two CLI plugins for `docker buildx` and `docker compose`.

## Step 4: check that the service runs

On Ubuntu, the package starts the `docker` service right away and enables it at boot. Check it:

```sh
sudo systemctl status docker
```

The output shows `active (running)`; press `q` to leave it. If the service does not run, start it with `sudo systemctl start docker`. To be sure that Docker and containerd start at every boot, enable both:

```sh
sudo systemctl enable docker.service
sudo systemctl enable containerd.service
```

## Step 5: let a normal user run docker

Only `root` and members of the `docker` group may open the Docker socket. A normal user who runs `docker` gets this error:

```text
permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
```

The package already created the `docker` group. Add your user to it:

```sh
sudo usermod -aG docker $USER
```

`-aG` appends the group to the user's groups; without `-a`, the user would lose their other groups. Group changes take effect at the next login. Log out and back in, or start a shell with the new group right away with `newgrp docker`. Then check the group:

```sh
getent group docker
```

```text
docker:x:995:student
```

The group number may differ; the user name at the end is what matters.

## Step 6: run a test container

The guide ends with a test:

```sh
docker run hello-world
```

If it prints "Hello from Docker!", Docker Engine works and your user can reach it. The last part of this module explains that output.

You have now done the full install. The next part shows two commands that tell you what you installed.

## Common pitfalls

> [!WARNING]
> - `usermod -G docker` without `-a` replaces all other groups of the user, including `sudo`.
> - The group change does not reach shells that are already open. Log in again or use `newgrp docker`.
> - The `docker` group gives root-level control of the machine. Add only trusted users.
> - The version string has to match `apt list --all-versions` exactly, including the `5:` at the start.

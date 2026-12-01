# Install Docker Engine And Run Hello World — Solution

You solve this lab with the official install steps for Ubuntu, the post-install step for the `docker` group, and two `docker` commands. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

Check that Docker is missing and that you can use `sudo`:

```sh
command -v docker || echo 'docker is not installed'
sudo -v && echo 'sudo works'
```

```text
docker is not installed
sudo works
```

## Step 2: add Docker's apt repository (check `engine-installed`)

Remove conflicting packages first. On this fresh machine `dpkg` reports each one as missing, and nothing is removed:

```sh
sudo apt remove $(dpkg --get-selections docker.io docker-compose docker-compose-v2 docker-doc docker-buildx podman-docker containerd runc | cut -f1)
```

Add Docker's GPG key and the repository:

```sh
sudo apt update
sudo apt install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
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

Check that the version you need is there:

```sh
apt list --all-versions docker-ce 2>/dev/null | head -3
```

```text
Listing...
docker-ce/noble 5:29.10.1-1~ubuntu.24.04~noble amd64
docker-ce/noble 5:29.10.0-1~ubuntu.24.04~noble amd64
```

## Step 3: install the pinned version (check `engine-installed`)

```sh
VERSION_STRING=5:29.10.1-1~ubuntu.24.04~noble
sudo apt install -y docker-ce=$VERSION_STRING docker-ce-cli=$VERSION_STRING containerd.io docker-buildx-plugin docker-compose-plugin
sudo systemctl enable --now docker
systemctl is-active docker
systemctl is-enabled docker
```

```text
active
enabled
```

The package started the service; `enable --now` makes sure it also starts at boot. The check `engine-installed` passes now.

## Step 4: let student run docker (check `docker-group`)

```sh
sudo usermod -aG docker student
newgrp docker
```

`newgrp docker` opens a new shell that already has the group, so you do not need to log out. Check it:

```sh
id -nG
docker info --format '{{.ServerVersion}}'
```

```text
student sudo users docker
29.10.1
```

The group list of your machine may hold more groups; `docker` must be one of them.

## Step 5: run hello-world (check `hello-world-ran`)

```sh
docker run --name hello-136-0301 hello-world
```

The output ends with the "Hello from Docker!" message and its four steps. Check the container:

```sh
docker ps -a --filter name=hello-136-0301
```

```text
CONTAINER ID   IMAGE         COMMAND    CREATED         STATUS                     PORTS     NAMES
7602543d5d87   hello-world   "/hello"   5 seconds ago   Exited (0) 4 seconds ago             hello-136-0301
```

## Step 6: save the Engine version (check `version-reported`)

```sh
docker version --format '{{.Server.Version}}' > /home/student/engine-version-136-0301.txt
cat /home/student/engine-version-136-0301.txt
```

```text
29.10.1
```

## Step 7: submit

Watch `astrona submit --watch` until every check is green, then stop it with Ctrl+C and grade for real:

```sh
astrona submit
```

`astrona submit` records the result and ends the attempt.

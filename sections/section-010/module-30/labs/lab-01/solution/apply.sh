#!/usr/bin/env bash
# Reference solution. It runs the learner's commands as the student user
# (as_student), so files and containers look as if the learner made them.
set -euo pipefail
[[ "$(cat /etc/astrona-lab-name 2>/dev/null)" == "ats-136-lab-010-03-01" ]] || { echo 'Refusing to run outside the lab VM ats-136-lab-010-03-01' >&2; exit 1; }
source "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/bootstrap/helpers.sh"
# The steps of docs.docker.com/engine/install/ubuntu with one pinned
# version (VERSION_STRING), then the Linux post-installation steps.
sudo apt-get update
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
sudo tee /etc/apt/sources.list.d/docker.sources >/dev/null <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF
sudo apt-get update
VERSION_STRING=5:29.10.1-1~ubuntu.24.04~noble
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y docker-ce=$VERSION_STRING docker-ce-cli=$VERSION_STRING containerd.io docker-buildx-plugin docker-compose-plugin
sudo systemctl enable --now docker
wait_for_docker
sudo usermod -aG docker student
as_student docker run --name hello-136-0301 hello-world
as_student sh -c 'docker version --format "{{.Server.Version}}" > engine-version-136-0301.txt'

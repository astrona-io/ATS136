# Summary

Docker Desktop runs Docker Engine in a small virtual machine for macOS and Windows desktops. On a Linux server you install Docker Engine itself, from Docker's apt repository, not Ubuntu's older `docker.io` package.

The install on Ubuntu follows the official guide: remove conflicting packages, add Docker's GPG key to `/etc/apt/keyrings` and the repository to `/etc/apt/sources.list.d/docker.sources`, then install `docker-ce`, `docker-ce-cli`, `containerd.io`, `docker-buildx-plugin` and `docker-compose-plugin`. Pin one version with `VERSION_STRING`, taken from `apt list --all-versions docker-ce`, so every machine runs the same Engine. The service starts at once and at boot. `sudo usermod -aG docker $USER` and a new login let a normal user run `docker` without `sudo`.

`docker version` shows the client and the server; only a working daemon fills the server block. `docker version --format '{{.Server.Version}}'` prints just the Engine version. `docker info` lists plugins, counts and settings. `docker run --name hello-136-0301 hello-world` pulls the image, runs it, and leaves a container in the `Exited (0)` state that `docker ps -a` shows.

Key facts to remember:

- Install from `download.docker.com` with pinned versions; the package name is `docker-ce`.
- Use `usermod -aG`, never `-G` alone, and log in again after the change.
- `permission denied` on the socket means a group problem; `Cannot connect to the Docker daemon` means the service is down.
- A stopped container keeps its name until you remove it.

<!-- astrona:playground:destroy -->

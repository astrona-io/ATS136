# Check The Installation With docker version And docker info

Two read-only commands tell you what you installed and whether it works: `docker version` and `docker info`. Both talk to `dockerd`, so they also prove that your user can reach the Docker socket.

## docker version

`docker version` prints the client and the server version. Here is the full output after the install of the previous part, on an `arm64` machine:

```sh
docker version
```

```text
Client: Docker Engine - Community
 Version:           29.10.1
 API version:       1.57
 Go version:        go1.27.4
 Git commit:        c48360f
 Built:             Tue Nov 24 19:44:06 2026
 OS/Arch:           linux/arm64
 Context:           default

Server: Docker Engine - Community
 Engine:
  Version:          29.10.1
  API version:      1.57 (minimum version 1.40)
  Go version:       go1.27.4
  Git commit:       54cd494
  Built:            Tue Nov 24 19:44:19 2026
  OS/Arch:          linux/arm64
  Experimental:     false
 containerd:
  Version:          v2.4.2
  GitCommit:        b7a25261e029d68978bbf290df0a62fc819b3c51
 runc:
  Version:          1.5.3
  GitCommit:        v1.5.3-0-g46365c62
 docker-init:
  Version:          0.19.0
  GitCommit:        de40ad0
```

The `Client` block is the `docker` program. The `Server` block is Docker Engine with the containerd and runc versions it uses. The `API version` lines show that the client and the server speak the same API. On a PC, `OS/Arch` says `linux/amd64`.

To print one value, use `--format` with a Go template. A template is a pattern with fields in double curly braces that Docker fills in:

```sh
docker version --format '{{.Server.Version}}'
```

```text
29.10.1
```

This is handy in scripts, for example to save the Engine version to a file.

## docker info

`docker info` describes the whole Engine: plugins, how many containers and images exist, and the main settings. The start of the output looks like this:

```sh
docker info
```

```text
Client: Docker Engine - Community
 Version:    29.10.1
 Context:    default
 Debug Mode: false
 Plugins:
  buildx: Docker Buildx (Docker Inc.)
    Version:  v0.39.1
    Path:     /usr/libexec/docker/cli-plugins/docker-buildx
  compose: Docker Compose (Docker Inc.)
    Version:  v5.8.1
    Path:     /usr/libexec/docker/cli-plugins/docker-compose

Server:
 Containers: 0
  Running: 0
  Paused: 0
  Stopped: 0
 Images: 0
 Server Version: 29.10.1
 Storage Driver: overlayfs
  driver-type: io.containerd.snapshotter.v1
 Logging Driver: json-file
```

The output is longer; this is the useful head. The `Plugins` list shows that the Buildx and Compose plugins are installed. `Containers` and `Images` count what the Engine stores. `Storage Driver: overlayfs` with `io.containerd.snapshotter.v1` means Docker Engine keeps images in containerd's image store, the default for new installs of Docker Engine 29.

## When the server does not answer

If `dockerd` does not run, both commands print the client part and then an error such as `Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?`. Check the service with `sudo systemctl status docker`. If the error says `permission denied`, the service runs but your user is not in the `docker` group yet, or the shell was opened before you joined it.

You can now tell a working install from a broken one. The last part runs a first real container.

## Common pitfalls

> [!WARNING]
> - `docker --version` prints only the client version, in one line. It does not prove that the server runs; `docker version` does.
> - `Cannot connect to the Docker daemon` and `permission denied` have different fixes: start the service, or join the `docker` group.

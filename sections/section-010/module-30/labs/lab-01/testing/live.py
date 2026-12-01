# Docker Engine from Docker's own apt repository, running and enabled.
if wants('engine-installed'):
    status = run(['dpkg-query', '-W', '-f', '${Status}', 'docker-ce'], success=False).stdout
    assert status == 'install ok installed', 'The package docker-ce is not installed'
    sources = run(['sh', '-c', 'cat /etc/apt/sources.list.d/*'], success=False).stdout
    assert 'download.docker.com/linux/ubuntu' in sources, "Docker's apt repository is not in the apt sources"
    policy = run(['apt-cache', 'policy', 'docker-ce']).stdout
    assert 'download.docker.com' in policy, 'docker-ce does not come from download.docker.com'
    for package in ('docker-ce-cli', 'containerd.io'):
        status = run(['dpkg-query', '-W', '-f', '${Status}', package], success=False).stdout
        assert status == 'install ok installed', f'The package {package} is not installed'
    active = run(['systemctl', 'is-active', 'docker'], success=False).stdout.strip()
    assert active == 'active', f'docker.service is {active}, not active'
    enabled = run(['systemctl', 'is-enabled', 'docker'], success=False).stdout.strip()
    assert enabled == 'enabled', f'docker.service is {enabled}, not enabled'

# student is in the docker group and reaches the daemon without sudo.
if wants('docker-group'):
    docker('version')
    groups = run(['id', '-nG', 'student']).stdout.split()
    assert 'docker' in groups, 'The user student is not in the docker group'
    info = run(['sudo', '-u', 'student', '-H', 'docker', 'info', '--format', '{{.ServerVersion}}'], success=False)
    assert info.returncode == 0 and info.stdout.strip(), 'The user student cannot reach Docker Engine without sudo'

# hello-world ran in the named container and finished without an error.
if wants('hello-world-ran'):
    container = inspect('container', PREFIX)
    image = container['Config']['Image']
    assert image in ('hello-world', 'hello-world:latest', 'docker.io/library/hello-world:latest'), f'{PREFIX} runs {image}, not hello-world'
    assert container['State']['Status'] == 'exited', f'{PREFIX} is {container["State"]["Status"]}, not exited'
    assert container['State']['ExitCode'] == 0, f'{PREFIX} exited with code {container["State"]["ExitCode"]}'

# The report file holds the server version of the running Engine.
if wants('version-reported'):
    report = read_file(STUDENT / 'engine-version-136-0301.txt')
    version = docker('version', '--format', '{{.Server.Version}}').stdout.strip()
    assert version, 'Docker Engine does not report a version'
    assert report == version, f'engine-version-136-0301.txt holds {report!r}, not the Engine version {version}'

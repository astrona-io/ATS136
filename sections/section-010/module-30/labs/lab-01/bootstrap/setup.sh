#!/usr/bin/env bash
# Starting state of ats-136-lab-010-03-01. vm/install.sh runs this file inside the lab VM
# as the VM administrator user, from /opt/astrona-lab.
set -euo pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/helpers.sh"
prepare_vm
# The VM starts without Docker Engine: installing it is the task.
if command -v docker >/dev/null; then
  echo 'The base image already has Docker; the install lab needs a VM without it' >&2
  exit 1
fi

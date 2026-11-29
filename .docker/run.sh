#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
image=regulatory-research-lab:latest
container=regulatory-research-lab
port="${PORT:-4001}"
docker build --tag "$image" --file .docker/Dockerfile .
exec docker run --name "$container" --init --rm --interactive --tty \
  --publish "127.0.0.1:${port}:4000" \
  --volume "$(pwd):/usr/src/app" "$image"

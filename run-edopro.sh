#!/usr/bin/env bash
set -e

project_dir="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
exec "$project_dir/build/gframe/EDOPro" -C "$project_dir" "$@"

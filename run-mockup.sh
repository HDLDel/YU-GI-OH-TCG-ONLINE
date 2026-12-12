#!/usr/bin/env bash
# run-mockup.sh - abre a prévia visual do novo tema
set -e

project_dir="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
binary="$project_dir/build/mockup/edopro-mockup"

if [ ! -x "$binary" ]; then
	echo "A prévia ainda não foi compilada."
	echo "Rode: ./build-edopro.sh"
	exit 1
fi

cd "$project_dir"
exec "$binary" "$@"

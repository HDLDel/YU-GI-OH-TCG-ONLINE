#!/usr/bin/env bash
set -euo pipefail

project_dir="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
multirole_dir="$project_dir/multirole"
payload_dir="$multirole_dir/payload"
runtime_dir="$multirole_dir/runtime"

for command_name in git cp find install python3; do
    command -v "$command_name" >/dev/null || {
        echo "Comando ausente: $command_name" >&2
        exit 1
    }
done

mkdir -p "$payload_dir" "$runtime_dir"

stage_repo() {
    local repo_name="$1"
    local source_dir="$2"
    local destination="$payload_dir/$repo_name"
    mkdir -p "$destination"
    cp -a "$source_dir"/. "$destination"/
    if [ ! -d "$destination/.git" ]; then
        git -C "$destination" init -q
        git -C "$destination" config user.name "EDOPro Multirole"
        git -C "$destination" config user.email "edopro-multirole@localhost"
    fi
    git -C "$destination" add -A
    git -C "$destination" diff --cached --quiet || \
        git -C "$destination" -c user.name="EDOPro Multirole" \
        -c user.email="edopro-multirole@localhost" commit -qm "Atualizar dados do projeto"
}

tmp_dir="$(mktemp -d)"
trap 'rm -rf "$tmp_dir"' EXIT
mkdir -p "$tmp_dir/scripts" "$tmp_dir/databases" "$tmp_dir/banlists" "$tmp_dir/bin"

cp -a "$project_dir/script"/. "$tmp_dir/scripts"/
cp -a "$project_dir/expansions/script"/. "$tmp_dir/scripts"/
cp -a "$project_dir/expansions"/*.cdb "$tmp_dir/databases"/
mv "$tmp_dir/databases/cartas_caseiras.cdb" "$tmp_dir/databases/zz_cartas_caseiras.cdb"
cp -a "$project_dir/lflists"/. "$tmp_dir/banlists"/
cp -a "$project_dir/libocgcore.so" "$tmp_dir/bin/libocgcore.so"

stage_repo scripts "$tmp_dir/scripts"
stage_repo databases "$tmp_dir/databases"
stage_repo banlists "$tmp_dir/banlists"
stage_repo bin "$tmp_dir/bin"

python3 - "$multirole_dir/config.json.template" "$multirole_dir/config.json" "$payload_dir" <<'PY'
import json
import pathlib
import sys

template, output, payload = map(pathlib.Path, sys.argv[1:])
config = json.loads(template.read_text(encoding="utf-8").replace("__PAYLOAD__", str(payload)))
pathlib.Path(output).write_text(json.dumps(config, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
PY

mkdir -p "$runtime_dir/tmp" "$runtime_dir/room-logs" "$runtime_dir/replays"
echo "Multirole preparado em: $multirole_dir"
echo "Configuração: $multirole_dir/config.json"
echo "Execute o binário dentro de $multirole_dir para manter os caminhos relativos corretos."

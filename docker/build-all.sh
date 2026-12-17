#!/usr/bin/env bash
# Rebuild toutes les cibles de test avec les identifiants de credentials.env.
set -euo pipefail   # stoppe au moindre échec, variable non définie = erreur

# Dossier où se trouve CE script (pour marcher quel que soit le dossier courant)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Charger la source unique des identifiants (set -a = exporte les variables)
set -a
source "${SCRIPT_DIR}/credentials.env"
set +a

# Petite fonction de build : $1 = nom d'image, $2 = dossier de contexte
build() {
    echo "==> Build $1 ($2)"
    docker build \
        --build-arg TEST_USER="${TEST_USER}" \
        --build-arg TEST_PASSWORD="${TEST_PASSWORD}" \
        -t "$1" "${SCRIPT_DIR}/$2"
}

build bruteforce-target http-basic
build http-form         http-form
build ssh-target        ssh
build ftp-target        ftp

echo "Toutes les cibles sont buildées avec TEST_USER=${TEST_USER}."
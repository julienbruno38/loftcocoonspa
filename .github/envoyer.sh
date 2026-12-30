#!/usr/bin/env bash
# Envoie les fichiers du site chez OVH en SFTP. Le mot de passe vient du secret OVH_MOT_DE_PASSE.
set -euo pipefail
if [ -z "${SSHPASS:-}" ]; then
  echo "::notice::Le secret OVH_MOT_DE_PASSE n'est pas encore enregistré : rien n'est envoyé."
  exit 0
fi
command -v sshpass >/dev/null || { sudo apt-get update -qq; sudo apt-get install -y -qq sshpass; }
sshpass -e sftp -oBatchMode=no -oPubkeyAuthentication=no -oStrictHostKeyChecking=accept-new \
  -P "$PORT" -b - "$UTILISATEUR@$HOTE" <<FIN
cd $DOSSIER
-mkdir img
-mkdir font
put -r *
FIN
echo "Site envoyé."

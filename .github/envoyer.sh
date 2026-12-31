#!/usr/bin/env bash
# Envoie les fichiers du site chez OVH en SFTP. Le mot de passe vient du secret OVH_MOT_DE_PASSE.
# L'accueil part en dernier, sous un autre nom, puis prend la place de l'ancien
# (la page d'attente d'OVH ne peut pas être écrasée, seulement renommée).
set -euo pipefail
if [ -z "${SSHPASS:-}" ]; then
  echo "::error::Le secret OVH_MOT_DE_PASSE est vide : rien n'est envoyé."
  exit 1
fi
command -v sshpass >/dev/null || { sudo apt-get update -qq; sudo apt-get install -y -qq sshpass; }
{
  echo "cd $DOSSIER"
  echo "ls -la"
  echo "-mkdir img"
  echo "-mkdir font"
  echo "-mkdir photos"
  for f in *; do [ "$f" = index.html ] || echo "put -r $f"; done
  echo "put .htaccess"
  echo "put index.html index.nouveau.html"
  echo "-rm index.precedent.html"
  echo "-rename index.html index.precedent.html"
  echo "rename index.nouveau.html index.html"
  echo "ls -la"
} | sshpass -e sftp -oBatchMode=no -oPubkeyAuthentication=no -oStrictHostKeyChecking=accept-new \
  -P "$PORT" -b - "$UTILISATEUR@$HOTE"
echo "Site envoyé."

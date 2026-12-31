# Visuels des publications Loft Cocoon Spa

Julien trouve une simple photo trop légère et n'aime pas les confettis. Il a validé ce style : photo plein cadre, grand titre Jost blanc en bas, une ligne de texte, 4 ou 5 images à faire défiler, adresse du site sur la dernière.

1. Écris un fichier JSON puis lance `python3 .claude/visuels.py images.json /tmp/visuels` (playwright et Chromium sont nécessaires).
2. Regarde chaque image : texte lisible, sujet de la photo non caché (sinon `"haut": true`), pas de coupure de mot.
3. Noms de fichiers toujours nouveaux : `photos/posts/NOM-1.jpg`, etc. Ne remplace jamais une image déjà utilisée.
4. Dépose les images dans `photos/posts/` et envoie sur `main` : elles ont besoin d'une adresse publique pour Metricool, mais aucune page ne doit les afficher. Ne le fais que si Julien a demandé ces visuels (message depuis Mon QG ou réponse « À refaire » sur une carte). Rien d'autre du site ne change. Attends la mise en ligne et vérifie chaque adresse.
5. Dans la carte de Mon QG (slug 79f3d405-c59b-49c5-a784-df5478ff38a8) : `medias` = la liste des adresses https://loftcocoonspa.fr/photos/posts/..., `media` = la première, `images` = les mêmes images réduites à 540 px de large, envoyées avec upload_asset (mets l'adresse `/_blob/...` rendue par l'outil), `image` = une photo de secours `lofts/NOM.jpg`.
6. Pour programmer une carte qui a `medias`, donne toute la liste à Metricool, dans l'ordre.

Faits et ton : ceux du site. Dernière date utile, prix, disponibilité : ne rien inventer.

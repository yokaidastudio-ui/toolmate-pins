# Agent Pinterest toolmate.fr : procédure de la semaine

But : envoyer du trafic de Pinterest vers toolmate.fr (site français de sorcellerie d'Amanda).
Test du 7/12/2026 à fin février 2027. Bilan fin février : sous ~30 clics sortants par mois, on arrête.
Langue : FRANÇAIS uniquement (tutoiement, ton chaleureux, jamais de contenu santé, pas d'italique dans les visuels).

## Chaque samedi soir : 7 épingles pour la semaine suivante (lundi → dimanche, 1 par jour)

1. **Ne rien dupliquer.** Lire `pins/journal.csv`. Un même lien ne revient pas avant 4 semaines ; une même URL + un même gabarit, jamais.
2. **Choisir 7 sujets** (mix sur la semaine) :
   - 3 articles du blog : priorité aux articles publiés dans les 14 derniers jours, puis aux anciens. Liste via WPVibe : `rest_api GET /wp/v2/posts?status=publish&per_page=100&orderby=date` sur https://toolmate.fr (fields id,link,title,date). Ne jamais épingler un article programmé (pas encore en ligne).
   - 2 outils gratuits : /pendule-oui-non/, /lune-du-jour/, /tirage-de-runes/, /generateur-de-sigil/, /tirage-de-breloques/, /quelle-sorciere-es-tu/
   - 1 hub : /plantes-magiques/, /ta-magie/, /runes/
   - 1 produit : /liber-umbrarum/ (grimoire numérique, 15 €) ou /grimoire-du-pendule/ (1,80 €)
   - Coller à l'actualité : pleine lune, sabbat, saison (ex. épingle date/événement la semaine d'une pleine lune).
3. **Choisir le gabarit** dans `kit/gabarits/` (aperçus dans `kit/apercus/`). Jamais 2 fois le même gabarit dans la semaine, jamais 2 jours de suite la même structure.
   - 01 photo plein cadre (article) · 02 phrase choc · 03 colonne photo/texte · 04 liste numérotée · 05 étapes 01-02-03 · 06 question · 07 outil gratuit OUI/PEUT-ÊTRE/NON (pendule uniquement, sinon adapter les 3 mots) · 08 citation · 09 date/événement · 10 produit sur parchemin.
4. **Textes de l'image** : titre court qui donne envie (hook : une situation ou une frustration de débutante), mot-clé du sujet dedans, bouton qui dit ce qu'on obtient (« Lire l'article → », « Essayer le pendule → »). Remplacer TOUS les textes exemples du gabarit (voir le HTML). Garder les marges : ne pas allonger un titre au point de toucher les bords, relire le rendu.
5. **Photo** : Unsplash via WPVibe `search_images` (orientation portrait), téléchargée avec `curl` depuis images.unsplash.com (`&w=1200`). Seul ce domaine est téléchargeable depuis le cloud. Pas de personnes reconnaissables en gros plan, pas de visage IA.
   - PLANTES : Unsplash aussi (décision d'Amanda du 03/12/2026 pour Pinterest, pour varier les visuels). Vérifier que la photo montre bien la bonne plante.
6. **Fabriquer** : écrire un `lot.json` (format en tête de `kit/build.py`), sorties dans `pins/AAAA-MM/AAAA-MM-JJ-slug.jpg`, puis `python3 kit/build.py lot.json`. Si Playwright manque : `pip install playwright --break-system-packages` (Chrome système dans /usr/bin/google-chrome). **Regarder chaque JPEG (outil Read)** : texte coupé, débordement, faute, photo qui cache le texte → corriger et refaire.
7. **Mettre en ligne** : `git add pins && git commit && git -c push.negotiate=true push` (branche main). URL publique : `https://raw.githubusercontent.com/yokaidastudio-ui/toolmate-pins/main/<chemin>`.
8. **Programmer dans Metricool** (`createScheduledPost`, blogId `7125662`, fuseau Europe/Paris) : 1 épingle/jour du lundi au dimanche à **19 h 30** (sauf meilleure heure connue), `draft: false`, `autoPublish: true`, providers pinterest, `media` = URL raw, `mediaAltText` descriptif.
   - `pinterestData.boardId` = nom exact du tableau : passer l'id numérique : « Rituels de lune » 1100637665124766650, « Sorcellerie pour débutantes » 1100637665124766647, « Herbier de sorcière » 1100637665124766653, « Divination : pendule, runes, breloques » 1100637665124766655 (le nom avec parenthèses n'est pas reconnu). Si un nom n'est pas reconnu, le noter dans le récap et utiliser « Sorcellerie pour débutantes ».
   - `pinTitle` (≤ 100 car.) avec le mot-clé ; `text` = description 2-3 phrases naturelles avec mots-clés (sorcellerie, débutante, rituel…) ; `pinLink` = URL + `?utm_source=pinterest&utm_medium=social&utm_campaign=epingles`.
9. **Journal** : ajouter une ligne par épingle dans `pins/journal.csv` (date_publication,lien,gabarit,tableau,titre,fichier,metricool_id), commit + push.
10. **Récap** (notification) en 5 lignes max : les 7 titres + jours, et tout problème. En fin de mois, ajouter les stats Pinterest du mois (Metricool : impressions, enregistrements, clics sortants) et l'avancée vers le seuil de 30 clics/mois.

## Ne jamais
- Toucher au site toolmate.fr (lecture seule), à Brevo, ou aux épingles déjà programmées par quelqu'un d'autre.
- Inventer un prix, une promo ou un contenu qui n'est pas sur la page liée.
- Publier en anglais (les anciennes épingles EN → Etsy restent telles quelles).

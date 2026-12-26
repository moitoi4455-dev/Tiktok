# Fiche personnages, décors, couleurs
Code : moteur.py (personnages, décors, légendes), partie1.py (scènes, musique, montage). `perso(c,x,y,echelle,type,t,...)`, pieds en (x,y).
- garcon : bonnet jaune-orange #F6A623, pompon blanc, sweat turquoise #23A6A0, jean bleu.
- mamie : chignon gris, lunettes rondes brunes, haut violet, jupe violet foncé, pas d'alliance.
- papi : bonnet turquoise à pompon, lunettes, moustache blanche, pull orange-brun ; suit=True : costume bleu nuit, nœud papillon rouge.
- papi_jeune : même bonnet, moustache brune, costume.
- mariee (Jeanne jeune) : cheveux roux, fleur bleue à gauche, voile, robe blanche à ceinture bleue, fossettes.
- jeanne (aujourd'hui) : cheveux blancs bouclés, MÊME fleur bleue, gilet vert, fossettes.
Décors : grenier, salon (cadre « Mariage » vide au centre), cuisine le soir, maison de papi, rue avec boulangerie, maison de Jeanne (porte bleue, fleurs grimpantes).
Photo : photo(...) en sépia, arche de fleurs, ombre au chignon en bas ; verso « Pour toujours, ta Jeanne. »
Voix : Speko, cartesia, voix c6ccfe32-6bee-484a-a8a2-7a51bee93f99, silences coupés, niveau égalisé, accélérée avec ffmpeg rubberband (tempo 1.09, 1.16 pour l'accroche). Fichiers 01.wav, 02.wav... dans un dossier.
Rendu : python3 partie1.py <voix> <travail> video (ou image 0,1,2 pour une planche de contrôle).
Musique : guitare douce en la mineur, 0.62 s par temps ; finir en majeur dans la partie 2.

# Skills gratuits pour agences

Des skills en français pour les agences du Québec. Un skill, c'est une méthode écrite que Claude ou Codex suit pour faire une tâche. Ici, chaque skill en fait une seule.

| Skill | Ce qu'il fait | Télécharger |
|---|---|---|
| [audit-video](skills/audit-video/SKILL.md) | Tu lui donnes un Reel, un TikTok, un Short ou une pub. Il te rend un tableau, moment par moment : l'accroche, le rythme, l'appel à l'action, le son et le texte à l'écran | [audit-video.zip](https://github.com/alexandrecomtois/skills-agences/releases/latest/download/audit-video.zip) |

## L'installer

**Dans Claude Code**, colle cette commande :

```
/plugin install audit-video --marketplace alexandrecomtois/skills-agences
```

**Dans Codex**, colle ces deux commandes dans le Terminal, une à la fois, puis commence une nouvelle conversation :

```
codex plugin marketplace add alexandrecomtois/skills-agences
codex plugin add audit-video@skills-agences
```

Tu as seulement l'application Codex? Écris-lui plutôt : « Installe ce skill : https://github.com/alexandrecomtois/skills-agences/tree/main/skills/audit-video »

**Dans Claude (web ou application)** : télécharge le fichier ZIP du tableau et ajoute-le à tes skills. L'exécution de code doit être activée.

**Ailleurs** : copie le contenu de [SKILL.md](skills/audit-video/SKILL.md) dans ta conversation, puis ajoute ta vidéo. Si ton IA ne lit pas les vidéos, donne-lui la transcription et des captures d'écran.

## L'essayer

Écris une demande comme celle-ci, avec le nom de ta vidéo :

> Audite cette vidéo : ma-video.mp4. Plateforme : Instagram. Public : propriétaires de restaurants. But : des réservations.

## Bon à savoir

- J'ai essayé `audit-video` seulement dans Claude Code et dans Codex, sur un exemple fictif. L'IA y lit des images fixes tirées de la vidéo et une transcription, donc elle n'entend ni le ton de voix ni la musique.
- Dans Claude Code et dans Codex, il te faut `ffmpeg`, le logiciel qui extrait les images de la vidéo. Whisper, qui transcrit la voix, est facultatif : sans lui, l'IA peut te demander la transcription. Les deux sont gratuits.
- Le tableau contient des hypothèses. Avant de changer ton montage, compare-les à ta vraie courbe de rétention (le graphique qui montre à quel moment les gens arrêtent de regarder).
- Demande l'accord de ton client avant de donner sa vidéo à une IA.

## Pour les dirigeants d'agences

Tu diriges une agence au Québec? Je parle d'agents IA dans ma communauté Skool, [Agences Québec + Agents IA](https://www.skool.com/alexcomtois). L'inscription est gratuite, sur approbation.

Alex Comtois

Licence [MIT](LICENSE) : tu peux utiliser ces skills, les modifier et les partager.

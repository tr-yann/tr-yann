# Portfolio Language File Naming Standard

This standard applies to all 20 numbered laboratories and their supporting portfolio documentation. It defines a single convention for language-specific files and folders. It does not change the scope, depth, technical content or evidence requirements of any laboratory.

## English

### File names

Use these suffixes consistently:

- English-only document: `document.en.md`
- French-only document: `document.fr.md`
- One document that genuinely contains both languages: `document.en-fr.md`

Use the same convention for other file types where a language suffix is needed. For example, `procedure.en.pdf`, `procedure.fr.pdf` and `procedure.en-fr.pdf`.

Do not use the former `_en`, `_fr`, `_EN_FR` or `_en-fr` filename patterns.

### Folder names

Keep structural folders language-neutral when they contain shared technical material, source code, tests or evidence. Examples include `01-context`, `02-architecture` and `tests`.

When a folder contains material in only one language, use `.en` or `.fr` at the end of its name. Use `.en-fr` only when the folder genuinely contains combined bilingual material.

### Repository entry point

Keep `README.md` as a short bilingual language index. Store the full overview in a clearly named file. Labs 01 to 18 use `README.en-fr.md`. Labs 19 and 20 use `README.en.md` and `README.fr.md`.

### Content and quality

A filename change must never reduce the content or technical maturity of a laboratory. Keep the English and French versions equivalent in scope, technical depth, examples, evidence, limitations and governance requirements. Update all internal links, tests and validation rules whenever a file is renamed.

Use clear professional language written for people. Avoid decorative symbols, pictographic markers, typographic em dashes and en dashes, and artificial or formulaic wording. A plain hyphen remains acceptable where required by a technical term or filename.

The quality workflow checks local links, anchors and the presence of English and French counterparts. A combined `.en-fr.md` document is accepted only when both languages are present in that document.

## Français

### Noms des fichiers

Utiliser systématiquement les suffixes suivants :

- Document uniquement en anglais : `document.en.md`
- Document uniquement en français : `document.fr.md`
- Document réunissant réellement les deux langues : `document.en-fr.md`

Appliquer la même convention aux autres formats lorsqu'un suffixe linguistique est nécessaire. Par exemple : `procedure.en.pdf`, `procedure.fr.pdf` et `procedure.en-fr.pdf`.

Ne plus utiliser les anciennes formes `_en`, `_fr`, `_EN_FR` ou `_en-fr` dans les noms de fichiers.

### Noms des dossiers

Conserver des noms neutres pour les dossiers structurels qui contiennent des éléments techniques partagés, du code source, des tests ou des preuves. Exemples : `01-context`, `02-architecture` et `tests`.

Lorsqu'un dossier contient des ressources dans une seule langue, terminer son nom par `.en` ou `.fr`. Utiliser `.en-fr` uniquement lorsque le dossier contient réellement des ressources bilingues réunies.

### Point d'entrée du dépôt

Conserver `README.md` comme index bilingue concis. Placer la présentation complète dans un fichier dont le nom indique clairement la langue. Les laboratoires 01 à 18 utilisent `README.en-fr.md`. Les laboratoires 19 et 20 utilisent `README.en.md` et `README.fr.md`.

### Contenu et qualité

Un changement de nom ne doit jamais réduire le contenu ni le niveau technique d'un laboratoire. Les versions anglaise et française doivent rester équivalentes en matière de périmètre, de profondeur technique, d'exemples, de preuves, de limites et d'exigences de gouvernance. Mettre à jour tous les liens internes, les tests et les règles de validation lors du renommage d'un fichier.

Employer un langage professionnel, clair et naturel, destiné à des lecteurs humains. Éviter les symboles décoratifs, les pictogrammes, les tirets cadratins et demi-cadratins, ainsi que les formulations artificielles ou mécaniques. Le trait d'union simple reste autorisé lorsqu'il est nécessaire dans un terme technique ou un nom de fichier.

Le workflow qualité vérifie les liens locaux, les ancres et la présence des versions anglaise et française. Un document `.en-fr.md` n'est accepté que s'il contient effectivement les deux langues.

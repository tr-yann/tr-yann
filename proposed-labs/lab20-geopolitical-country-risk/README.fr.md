# Laboratoire 20 : Intelligence géopolitique et risque pays

**Statut :** Prototype avancé hébergé dans le dépôt central du portfolio. Le dépôt autonome n'est pas encore créé.  
**Positionnement :** Parcours B prioritaire. Le parcours A contribue à l'analyse cyber, des infrastructures essentielles, des fournisseurs et de la résilience opérationnelle.  
**Parcours couverts :** Emploi, conseil et entrepreneuriat, recherche doctorale, institutions et développement d'entreprise ou investissement.

## Contenu du prototype

Le prototype met en œuvre des composants analytiques délimités :
- Cotation pondérée du risque pays tenant compte des éléments probants, en distinguant exposition inhérente, efficacité des contrôles, exposition résiduelle et couverture documentaire.
- Validation et structuration d'au moins trois scénarios géopolitiques, avec facteurs moteurs, indicateurs d'alerte précoce, impacts métiers, options de réponse, horizon et niveau de confiance de l'analyste.
- Statut obligatoirement provisoire lorsque la couverture documentaire pondérée est inférieure à 70 %.
- Validation des notes ordinales, détection des dimensions en doublon et contrôle de cohérence des scénarios.
- Absence de pondération probabiliste, de prévision, de validation juridique des sanctions ou de décision juridique automatisée.

## Exécution

Depuis ce répertoire :

```bash
python -m unittest discover -s . -p 'test_*.py' -v
```

## Livrables attendus au niveau avancé

1. Profil pays avec registre de sources datées et méthode de collecte.
2. Taxonomie du risque pays et méthodologie de notation.
3. Registre des risques distinguant exposition inhérente, contrôles et exposition résiduelle.
4. Rapport de couverture documentaire et de qualité des sources.
5. Scénarios central, défavorable et sévère mais plausible, avec signaux d'alerte et seuils de déclenchement.
6. Note de décision sur l'entrée sur un marché ou l'investissement.
7. Annexes sur l'exposition des fournisseurs, acquisitions et infrastructures essentielles.
8. Processus de filtrage sanctions et contrôles à l'exportation, avec limites juridiques explicites.
9. Protocole de suivi, matrice de déclenchement et journal des évolutions.
10. Note exécutive et annexe spécialisée en français et en anglais.

## Limites et intégrité

Les notes ordinales structurent le jugement de l'analyste. Elles ne sont ni des probabilités calibrées ni des prévisions. Les indicateurs nationaux ne déterminent pas l'exposition d'une entreprise, d'un site ou d'une personne. Le filtrage sanctions et exportations exige des listes officielles à jour, l'analyse de la détention et du contrôle, ainsi qu'une revue juridique qualifiée.

La recherche documentaire n'est pas du renseignement de terrain. Aucun accès privilégié, service d'intelligence en temps réel, validation juridique, conseil en investissement ou adoption opérationnelle n'est revendiqué. Les sources doivent être datées, les hypothèses distinguées des faits et les affirmations contradictoires explicitées.

La version anglaise et la spécification bilingue complètent ce document. Les deux versions doivent rester équivalentes sur le fond.

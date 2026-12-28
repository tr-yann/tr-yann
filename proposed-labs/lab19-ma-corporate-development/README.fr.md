# Laboratoire 19 : Fusions, acquisitions et développement d'entreprise

**Statut :** Prototype avancé hébergé dans le dépôt central du portfolio. Le dépôt autonome n'est pas encore créé.  
**Positionnement :** Parcours B prioritaire. Le parcours A apporte les dimensions technologie, cybersécurité, protection des données, résilience industrielle et intégration.  
**Parcours couverts :** Emploi, conseil et entrepreneuriat, recherche doctorale, institutions et développement d'entreprise ou investissement.

## Contenu du prototype

Le prototype comprend des composants exécutables d'aide à la décision :
- Présélection pondérée des cibles, avec niveau de confiance des éléments probants et seuil minimal de couverture.
- Modèle déterministe d'actualisation des flux de trésorerie, avec hypothèses explicites de chiffre d'affaires, marge, amortissements, investissements, besoin en fonds de roulement, synergies et coûts d'intégration.
- Passage de la valeur d'entreprise à la valeur des capitaux propres, en isolant dette brute, trésorerie, éléments assimilables à de la dette et insuffisance de BFR.
- Validation des entrées et tests de non-régression sur les seuils probants, les pondérations, le rapprochement de valorisation et les contraintes de taux d'actualisation.

## Exécution

Depuis ce répertoire :

```bash
python -m unittest discover -s . -p 'test_*.py' -v
```

## Livrables attendus au niveau avancé

1. Thèse stratégique et note destinée au comité d'investissement.
2. Univers de cibles, critères de présélection, liste courte et justification des exclusions.
3. Plan de diligences intégré couvrant les volets commercial, financier, juridique, fiscal, opérationnel, technologique, cyber, données, ressources humaines, ESG et géopolitique.
4. Registre des preuves, demandes documentaires, questions d'entretien, constats et seuils d'escalade.
5. Modèle financier documenté, hypothèses, scénarios central, défavorable et favorable, sensibilités et fourchette de valorisation.
6. Analyse des options de structuration et note de préparation des négociations.
7. Gouvernance de l'opération, droits de décision et matrice de répartition des risques.
8. Préparation du premier jour, plan d'intégration à 100 jours et modèle opérationnel cible.
9. Registre des synergies, coûts d'intégration, effets négatifs et indicateurs de réalisation.
10. Synthèse exécutive et annexes spécialisées en français et en anglais.

## Limites et intégrité

Le DCF est un moteur analytique illustratif et non un modèle transactionnel complet. Il ne remplace pas l'analyse de qualité des résultats, les comparables, l'analyse du financement, les travaux juridiques, fiscaux ou comptables ni une revue indépendante. Les synergies et coûts d'intégration doivent être justifiés et ne pas être comptés deux fois.

Utiliser uniquement des données fictives ou des informations publiques correctement sourcées. Aucun accès à une salle de données confidentielle, mandat client, transaction réelle, avis juridique, fiscal ou comptable, conseil en investissement ou recommandation d'acquisition n'est revendiqué. Les sujets réglementés doivent être confiés à des professionnels qualifiés.

La version anglaise et la spécification bilingue complètent ce document. Les deux versions doivent rester équivalentes sur le fond.

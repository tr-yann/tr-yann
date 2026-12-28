# Lab 19 prototype - M&A and Corporate Development

**Status / Statut :** Advanced prototype staged in the central portfolio repository. The standalone repository is not yet created.  
**Door:** B primary; Door A supporting through technology, cybersecurity, privacy, operational resilience and integration assurance.  
**Pathways:** EMP · CONSULT · PHD · INST · ENTERPRISE.

## English

This prototype adds executable decision-support components to the approved Lab 19 specification:

- Weighted target screening with explicit evidence confidence and a minimum evidence gate.
- Deterministic discounted cash-flow model with explicit revenue, margin, D&A, capex, working-capital, synergy-realisation and integration-cost assumptions.
- Enterprise-to-equity bridge with gross debt, cash, debt-like items and working-capital shortfall shown separately.
- Input validation and regression tests for evidence thresholds, weight integrity, valuation bridge and discount-rate constraints.

Run from this directory:

```bash
python -m unittest discover -s . -p 'test_*.py' -v
```

The DCF is an illustrative analytical engine, not a complete transaction model. It does not replace quality-of-earnings work, comparables, precedent transactions, financing analysis, tax structuring, purchase accounting, legal diligence or independent model review. Synergies and integration costs must be independently supported and must not be double counted. The model must not be used as an acquisition recommendation.

## Français

Ce prototype ajoute des composants exécutables à la spécification avancée du Lab 19 :

- Présélection pondérée des cibles, avec niveau de confiance des éléments probants et seuil minimal de couverture.
- Modèle DCF déterministe avec hypothèses explicites de chiffre d'affaires, marge, amortissements, investissements, besoin en fonds de roulement, réalisation des synergies et coûts d'intégration.
- Passage de la valeur d'entreprise à la valeur des capitaux propres, en isolant dette brute, trésorerie, éléments assimilables à de la dette et insuffisance de BFR.
- Validation des entrées et tests de non-régression sur les seuils probants, les pondérations, le rapprochement de valorisation et les contraintes de taux d'actualisation.

Le DCF reste un moteur analytique illustratif et ne constitue pas un modèle transactionnel complet. Il ne remplace ni l'analyse de qualité des résultats, ni les comparables, ni l'analyse du financement, ni les travaux juridiques, fiscaux ou comptables, ni une revue indépendante. Les synergies et coûts d'intégration doivent être justifiés et ne pas être comptés deux fois.

## Scope and assurance boundary / Périmètre et limites

Fictional or properly sourced public data only. No confidential data-room access, transaction execution, client mandate, legal/tax/accounting opinion or investment advice is claimed. The prototype remains subject to full bilingual workpapers, scenario valuation, market comparables, diligence request lists, negotiation and integration artefacts, independent review and migration into the future standalone repository.

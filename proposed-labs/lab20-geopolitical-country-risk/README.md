# Lab 20 prototype - Geopolitical and Country Risk Intelligence

**Status / Statut :** Advanced prototype staged in the central portfolio repository. The standalone repository is not yet created.  
**Door:** B primary; Door A supports cyber, critical infrastructure, supplier and operational resilience analysis.  
**Pathways:** EMP · CONSULT · PHD · INST · ENTERPRISE.

## English

This prototype implements two bounded analytical components from the approved Lab 20 specification:

- Evidence-aware weighted country-risk scoring, separating inherent exposure, control effectiveness, residual exposure and evidence coverage.
- Validation and structured output for at least three geopolitical scenarios, including drivers, early-warning indicators, business impacts, response options, horizon and analyst confidence.
- Explicit provisional status when weighted evidence coverage is below 70%, with validation of ordinal ratings, duplicate dimensions and scenario integrity.
- No probability weighting, predictive claim, sanctions clearance or automated legal determination.

Run from this directory:

```bash
python -m unittest discover -s . -p 'test_*.py' -v
```

## Français

Ce prototype met en œuvre deux composants analytiques délimités de la spécification avancée du Lab 20 :

- Cotation pondérée du risque pays tenant compte des éléments probants, en distinguant exposition inhérente, efficacité des contrôles, exposition résiduelle et couverture documentaire.
- Validation et structuration d'au moins trois scénarios géopolitiques : facteurs moteurs, indicateurs d'alerte précoce, impacts métiers, options de réponse, horizon et niveau de confiance de l'analyste.
- Une couverture documentaire insuffisante rend obligatoirement la cotation provisoire.
- Aucune pondération probabiliste, prévision, validation de conformité aux sanctions ou décision juridique automatisée.

## Scope and assurance boundary / Périmètre et limites

Ordinal scores structure analyst judgement; they are not calibrated probabilities or deterministic forecasts. Country-level indicators do not establish firm-, site- or person-level exposure. Sanctions and export-control screening requires current authoritative lists, ownership/control analysis and qualified legal review. Desk research is not field intelligence. The prototype remains subject to dated country source registers, scenario case studies, monitoring protocols, bilingual executive deliverables, independent review and migration into the future standalone repository.

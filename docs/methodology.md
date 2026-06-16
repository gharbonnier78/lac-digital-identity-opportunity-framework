# Methodology

## 1. Unit of analysis

The unit of analysis is a **country-level identity ecosystem**, not a single
credential or vendor platform. A country can have parallel systems, multiple
identity authorities, federal/state divergence, and different assurance levels.

## 2. Analytical layers

The framework separates five dimensions:

1. **Foundational integrity** - civil registration, unique identity, lifecycle
   updates, deduplication, and authoritative feeder systems.
2. **Technical capability** - credentials, biometrics, authentication, portals,
   APIs, wallets, and digital signatures.
3. **Trust and governance** - legal status, data protection, consent, redress,
   transparency, oversight, and breach handling.
4. **Adoption and service value** - active users, relying parties, integrated
   services, transactions, inclusion, and citizen outcomes.
5. **Interoperability and sustainability** - domestic federation, idLAC or other
   cross-border recognition, funding, operations, skills, and architectural
   sovereignty.

## 3. Maturity archetypes

The four archetypes are adapted from the technology/governance/ecosystem logic
used in the IN Groupe white paper:

- **Nascent:** foundations or operational authentication are missing.
- **Technology-focused:** deployment exists, but trust/governance is incomplete.
- **Regulation-driven:** governance exists, but ecosystem adoption is weak.
- **Leader:** technology, governance, and multi-sector activation converge.

The archetypes are diagnostic conversations, not prestige labels.

## 4. Opportunity model

Commercial opportunity is not the inverse of maturity. A high-need country may
be difficult to execute in, while a relatively mature country may have a valuable
missing orchestration layer.

The preferred future model is a weighted geometric mean:

```text
Opportunity = 100 x product(z_k ^ w_k)
```

where each normalized `z_k` represents:

- foundational readiness;
- gap severity;
- adoption potential;
- modernization momentum;
- interoperability pressure;
- financing probability;
- institutional ability to execute.

The geometric form creates a gate effect: extremely low feasibility cannot be
fully compensated by high need.

## 5. Robustness program

A publication-ready version should compare:

- K-means;
- K-medoids with Gower distance;
- Ward hierarchical clustering;
- Gaussian mixture models where suitable;
- bootstrap stability;
- leave-one-variable-out sensitivity;
- alternative weighting schemes;
- classifications with and without opportunity variables.

## 6. Validation standard

A country claim should be supported by at least one authoritative source, and
important claims should be triangulated with a second independent source.
Operational metrics should include observation dates, denominators, and precise
definitions.

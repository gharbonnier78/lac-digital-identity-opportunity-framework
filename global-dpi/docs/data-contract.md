# Source-specific caveats and data contract
Snapshot 2026-12-02. World Bank STEP DS00005: 299,998 rows and 21 columns, CC BY 4.0, daily updates, IPF since FY2020. Supplier country is registration, not ultimate origin; subcontractors and cofinancing excluded; JV total divided equally across members in publisher data. Source https://financesone.worldbank.org/contract-awards-in-investment-project-financing-since-fy-2020/DS00005. Do not treat allocated JV values as actual revenue splits; deduplicate contracts before contract counts; preserve supplier allocation separately. Compare against source-native definitions.
PSA notice dated 2026-12-01 records event on 2026-11-09. 28 attendees, not bid count. Never estimate tender competitiveness from attendance alone.
DPGA pilot (as of 2026-10-17) counts one DPG in one public service in one country; deployments are not unique countries or contracts. 22 MOSIP deployments, 6 live/16 pilots; use source-defined population.

## Normalized records
Contract table: source_id, source_contract_id, lot_id, amendment_id, project_id, buyer_id, award_date, signing_date, currency, original_value, usd_value, value_type, procurement_method, status, allocation_rule, retrieved_at.
Party table: legal_entity_id, legal_name, original_name, registration_country, ultimate_parent_id, ownership_asof, LEI, source_url.
Relationship table: subject_id, predicate, object_id, system_id, scope, start_date, end_date, asof, evidence_grade, source_url, exact_locator, limitation, verification_status.
Metrics by jurisdiction, pillar, component, period and procedure, not by arbitrary aggregate. HHI 0-1 or 0-10,000 explicitly specify. Unknown ownership retained separate; no implicit attribution. Source coverage and denominator audit required.

## Acceptance gates
G1 snapshot hash + license; G2 validated role and scope; G3 entity linkage and temporal review; G4 duplicate/JV allocation review; G5 denominator and missingness audit; G6 independent reproducibility and challenge. No market share until G5 passes.
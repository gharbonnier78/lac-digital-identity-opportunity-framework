# Bidder-level industrial research protocol
The red-ocean hypothesis concerns contestability by component, not a country award map. Analyze the eleven primary scopes in data/subsegment-awards.csv; split further when lots support it (ABIS, liveness/PAD, capture hardware, authentication, core registry, credentials, wallets, payment switch, clearing/settlement, API exchange, integration, lifecycle operations).
## Sources
- World Bank detailed award notices and IPF Procurement Regulations: https://aemqa-en.worldbank.org/ext/en/what-we-do/project-procurement/framework
- TED result notices and tender statistics: https://docs.ted.europa.eu/eforms/latest/schema/competition-results.html
- OCDS bid status codelists: https://standard.open-contracting.org/profiles/eforms/latest/en/reference/codelists/
- Buyer portals, bid opening minutes, tender evaluation records, public procurement registries.
- Platform directories and corporate filings are capability evidence, not proof of participation.
## Data model
Procurement/lot: project ID, reference, country, buyer, method, segment, scope, invitation and result dates. Bid: bid ID, tenderer legal ID, consortium ID and members, stage and outcome, price, currency, reason, source and observation dates. Entity: source IDs, normalized legal name, registration country, parent ownership at date. Incumbency: system/component, prior contract, active interval, award/renewal/replacement evidence. Unknown separate. Preserve actual source status and normalized status.
## Metrics
Unique actor count per segment and stage; submissions/admissible bids per lot; single-bid share; wins and rejection rates conditional on disclosed submissions; incumbent renewal/replacement and first-observed qualified entrants; legal-entity and parent-level shares separately. Report disclosure coverage before rates. No inference of rejection from not winning. First observed award does not establish actual market entry. Do not equate attendance with bids or directory listing with tender participation.
## Current observed evidence
32 RFB, 1 RFP, 24 Direct Selection, 18 other consultant-selection methods in the 75 accepted contracts. 77 supplier IDs, of which 41 occur in direct DPI contracts. A source ID is not a unique industrial group.
Georgia IPS 2023: 3 bids, winner Montran, evaluated nonwinner Tietoevry Banking Latvia, rejected Fidelity Information Services; award notice USD850k, STEP amount USD1.918m disputed, excluded from current value cohort. Rwanda AMBAS: winning Huza-Labs/TECH5/QT consortium and one reported nonresponsive competitor; secondary mirror https://tendercast.org/opportunities/170b92b52e3d4af637d3, original OP00479041 detail not accessible; completeness uncertain. Philippines: 28 pre-bid attendees, not submitted offers. Sweden migration ABIS: adjacent segment, secondary award listing; named nonwinners not complete bid-count evidence.
## Validation
Preserve source and document version, check reference and lot matches; record publication vs award event dates; verify named bidders and outcomes; maintain consortium membership and ownership history; sample unreviewed and excluded candidates for recall and precision; compare within homogeneous methods, regions, years and scope. No universal red-ocean claim, no margin inference from award prices.

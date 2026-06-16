# Contributing

Contributions are welcome when they improve evidence quality, reproducibility,
or country coverage.

## Preferred contributions

- official country sources for identity, civil registry, authentication, or usage;
- corrected metadata or same-year adoption values;
- public procurement references and award notices;
- verified relying-party, service, or authentication-transaction metrics;
- legal references for redress, data protection, and digital credential status;
- reproducible clustering or robustness tests.

## Evidence requirements

Every factual change should include:

1. source title and publisher;
2. stable URL or document identifier;
3. publication or access date;
4. exact field affected;
5. explanation of whether it changes structure, adoption, trust, interoperability,
   or opportunity scoring.

Vendor material may be used as a lead or architecture example, but not as the
sole basis for a government-status or procurement claim.

## Pull-request checklist

- [ ] `python scripts/validate_data.py` passes.
- [ ] `make paper` succeeds.
- [ ] New claims are source-traceable.
- [ ] Preliminary estimates remain clearly labeled.
- [ ] Third-party copyrighted publications are not committed.

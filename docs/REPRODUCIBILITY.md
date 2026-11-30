# Research protocol: OWASP Security Labs

Status: planned reproducibility work; AI-assisted protocol, not historical evidence or a completed experiment.

## Research question
Which security controls prevent common application vulnerability classes?

## Method and scope
Create isolated synthetic exercises for access control, input validation, configuration and logging. Document fixed controls and regression tests.
Only owned or explicitly authorized environments. Default to offline fixtures; never use production credentials or third-party private data.

## Required evidence
Per-exercise scope, expected behavior, observed behavior and fix.
Record tool versions, date, environment, expected and actual results, limitations and independent retest status. Keep confidential evidence outside the public repository.

## Acceptance criteria
- Positive and negative controls are documented.
- A second run reproduces the result.
- Remediation has a corresponding regression test.
- Unverified hypotheses are labeled as such; no CVE, bounty or impact claim without evidence and authorization.

## Reference to consult
OWASP Top 10. Reference listed for further reading, not a claim of completed review.

## Publication checklist
- [ ] Recover original material and confirm rights to publish.
- [ ] Implement or recover a synthetic lab.
- [ ] Execute and record tests.
- [ ] Review secrets, identifiers and disclosure permissions.
- [ ] Publish reviewed results and limitations.

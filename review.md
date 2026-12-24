# PC-90729 review record

24 December 2026. All checks below were internal. The submission is a written proof. There is no official machine checker for this problem.

## Development and first review

We tried to pass from a bound on correlations to approximate circuit preparation. Arbitrarily large column dimensions make conversion from tests on separate observables to trace distance expensive. Also, a local recovery can leave a large environment. These are the reasons for targeting mutual information and testing the physical swap on two purifications. Recovering a pure input on the entire enlarged space would require extra control. By comparing a vector with its physical swap one only needs purity of its physical marginal up to a dimension-independent error.

The first review clarified the requirement that the on-column time reversal is identical in each column. The assembly specifies both conventions for the trace norm and retains an explicit factor two. We checked that the inserted cell in the odd layout never changes the input of an incident kept block and that a nonincident gap is always available to shorten.

## Complete review of the assembled version

* Rechecked both milestones against the original statement, including nonperiodic gates, arbitrary fixed range, multiplicity in the definition of the gap and the supremum over widths. Searched for other contributions under this number. The physical cylinder argument and the one-dimensional theorem are credited in the plane proof.
* Plane argument. Checked the finite multiplicity from the Schmidt decomposition, factorization of the finite commutants, compatibility on consecutive block supports, disjoint gate layers, interpolation and inverse charts. After one quotient the range is controlled even though there need not be a circuit on the quotient. Exact independence on the chain of rings permits the second quotient.
* Robust argument. Checked the complement projection and its two independent boundary strips, the shift on the overlap, the inverse maps, and the 18 block tests. The estimates use the pure-vector formula before the union bound.
* Finite ring. Recalculated the fidelity estimate, the two applications of contractivity, four successive restorations and product error. The swap is confined to the physical systems. Conjugation of a test back to the product input uses only the incident gap gates, even when a buffer is entangled within a kept block. Rechecked the squared overlap and the doubly stochastic bound on the odd ring, including mixed states.
* Strip estimate. Rechecked the two external propositions and hypotheses against the linked preprint and the linked Lean statements. In particular the distance to the empty cut, the diameter of supports after folding, arbitrary width down to a fixed allowed width, padded sites, scale thresholds and uniformity of constants all apply. Verified that the enlarged collar is sublinear even in the extended range. Checked the factor two in the final contradiction.
* Reproduced the optional geometric and arithmetic checks with assertions enabled, including 36,848 folded distances and the interval checks through even length 10,000. Checked the proof links, scope statements and reproduction instructions.

The complete pass on this version found no further defect. The external propositions remain cited inputs to the spectral result. The repository contains no formal verification of our proofs.

# Adversarial Verification Rubrics

Use these domain-specific rubrics when executing as an `adversarial-verifier` node.

---

## 1. Code Review & Refactoring Rubric

### Disproof Questions
1. **Compilation & Execution**: Does the change introduce syntax errors, broken imports, or missing dependencies?
2. **Side Effects**: Does modifying this function signature break downstream callers elsewhere in the codebase?
3. **Performance Impact**: Does this introduce an $O(N^2)$ loop or memory leak on large inputs?
4. **Boundary Conditions**: Has the change been tested against `null`, `undefined`, empty collections, zero values, and extreme bounds?

---

## 2. Security Vulnerability Rubric

### Disproof Questions
1. **Reachability**: Is the flagged code path reachable from untrusted external inputs, or is it dead code / internal utility?
2. **Mitigating Controls**: Is there a web application firewall (WAF), middleware, or type-system check upstream that prevents exploitation?
3. **Exploitability**: Can a concrete proof-of-concept payload be constructed, or is the warning purely theoretical?

---

## 3. Fact & Claim Verification Rubric

### Disproof Questions
1. **Source Quotation**: Does the cited source document explicitly state the claim, or is it an extrapolation by the worker agent?
2. **Recency**: Is the information out of date based on newer documentation or API deprecations?
3. **Contradictions**: Are there contradictory statements elsewhere in the source corpus?

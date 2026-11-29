# S041 verification-integrity candidate

Derived from the frozen 2/6 edit-arguments baseline. The only agent change is an explicit existing-test integrity guard: do not edit existing tests, check the test-tree diff before trusting verification and submit, restore only agent-modified test files, then rerun the narrow test against production-only changes.

This candidate has no official evaluator result. It must not replace the frozen baseline unless a paired official run improves PASS without regression.

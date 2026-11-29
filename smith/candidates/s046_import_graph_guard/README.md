# S046 import-graph guard candidate

Derived from the frozen official 2/6 edit-arguments baseline. The only agent change is a conditional guard after deleting, renaming or moving a module: search tracked imports for the old module name and run one package import/compile smoke before submit.

No official evaluator result. Do not promote without a paired official improvement.

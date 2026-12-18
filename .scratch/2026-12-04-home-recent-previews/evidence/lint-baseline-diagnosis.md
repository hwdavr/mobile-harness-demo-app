# Lint baseline diagnosis

- `design/lint-alignment-check.log`: full-design check fails with 456 findings; source and candidate reopen and reviewed diff passes.
- Comparing rule, relative path and message with `design/lint-alignment-check/lint-source.json`, 393 of the 456 match the original Home frame exactly. The other 63 match the same rule and message somewhere in the source; they occur in copied/detached folder and FAB component descendants. The latter comparison is supporting evidence, not proof of one-to-one identity.
- `harness/scripts/design_adapters/design_check.py`, `lint_keys` and `check_openpencil`: baseline is filtered to the candidate frame names, and the comparison key includes the frame name. The six new full-screen candidate names do not exist in the source, so unchanged inherited findings are reported as new.
- The supported `--variant` alias maps candidate names to a source base, but the adapter permits it for generated text/hide variants; these full designs add, remove and move layers and are not eligible. It would be an invalid bypass to use that flag here.
- The gate remains FAIL. This is a comparison limitation for faithful new full-screen clones; whether its authoritative harness should change requires the separate harness workflow. Original low-contrast labels also remain a real design-system issue requiring a compliant revision or explicit exception.

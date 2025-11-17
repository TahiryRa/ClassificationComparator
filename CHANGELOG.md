# Changelog

All notable changes to this project are documented in this file.

## [v3] - 2025-11-17
- Fix: `run_regression` — removed `stratify=y` (incompatible with regression) and corrected call to `regressor_metrics`.
- Security: replaced unsafe `eval()` with `ast.literal_eval()` for CLI/GUI parameter parsing.
- Refactor: centralized classification metrics into `evaluation.default_classifier_metrics` and updated `classifier_models` to use it.
- Cleanup: removed duplicated `classifier_metrics` implementations from model classes and provided a default in `classifier_models.base`.
- Bugfix: GUI scaling combobox now returns backend keys ("standard","minmax","none") so scaling is applied correctly.
- Robustness: use `with open(...)` when exporting text metrics to ensure files are closed.
- Style: normalized indentation (tabs -> 4 spaces) and minor formatting cleanups.
- Tests: smoke tests for classification and regression verified locally.

Notes:
- Consider adding unit tests (pytest) and a linter (ruff/flake8) for further quality enforcement.

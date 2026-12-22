# Code review checklist

- Correctness: expected behavior, edge cases, errors, and input validation.
- Security: least privilege, secret handling, authorization, injection, and dependency risk.
- Maintainability: names, small functions, clear boundaries, avoiding unnecessary abstraction.
- Reliability: timeouts, retries only where safe, cleanup, and meaningful logs.
- Tests: regression for the change, boundary cases, and end-to-end smoke test.
- Performance: measure bottlenecks first; avoid speculative optimization.
- Accessibility: keyboard navigation, labels and focus if UI changes.
- Report the file/line, impact, proposed fix, and evidence. Separate blockers from preferences.

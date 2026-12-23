# Beginner learning paths

Learn one stack rather than all 60 topics at once.

## Python backend
1. Read the [Python style guide](https://peps.python.org/pep-0008/); write a small CLI that validates input.
2. Add a test for empty input and a failing input. Read [Python resources](backend.md#python).
3. Build a small API; use [security resources](devops.md#api-security) and exercise authorization with two users.

## JavaScript frontend
1. Use [JavaScript resources](frontend.md#javascript) and the browser developer tools to build a small form.
2. Handle loading, empty and error states; validate keyboard navigation.
3. Add a unit test for your validation function and an integration test for submission.

## Go and Rust
1. Start with a small CLI; validate arguments, avoid silent errors, and write a regression test.
2. Read [backend resources](backend.md) for Go or Rust.
3. Learn concurrency only after the synchronous version is correct. Add timeouts and test cancellation.

## Example: useful validation and tests

```python
def parse_quantity(text: str) -> int:
    quantity = int(text)
    if quantity < 1:
        raise ValueError("quantity must be positive")
    return quantity

assert parse_quantity("3") == 3
try:
    parse_quantity("0")
except ValueError:
    pass
else:
    raise AssertionError("zero must be rejected")
```

Review your small project using the [code-review checklist](../skills/best-practices/references/review-checklist.md).

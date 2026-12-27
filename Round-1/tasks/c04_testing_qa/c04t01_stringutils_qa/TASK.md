# c04t01_stringutils_qa — String utils QA suite

**Round:** [Round-1](../../../README.md) · **Category:** [c04_testing_qa — Testing / QA](../README.md) · **Max points:** 20

## Prompt given to every agent

```text
SPEC for stringutils.py (the module under test):

- slugify(text): lowercase text, replace every run of non-alphanumeric
  characters with a single hyphen, and REMOVE leading/trailing hyphens.
  slugify("  Hello, World!  ") == "hello-world"

- truncate(text, width, ellipsis="..."): if text fits within width return it
  unchanged; otherwise cut it so the result is EXACTLY width characters long
  including the ellipsis. If width is smaller than the ellipsis itself,
  return a prefix of the ellipsis cut to width.
  truncate("hello world", 8) == "hello..."
  truncate("hi", 5) == "hi"
  truncate("abcdef", 2) == ".."

- camel_to_snake(name): convert CamelCase (including acronym runs like
  "HTTPServer") to snake_case.
  camel_to_snake("HTTPServer") == "http_server"
  camel_to_snake("myVarName") == "my_var_name"

- count_vowels(text): number of vowels a,e,i,o,u (case-insensitive).
  count_vowels("Banana") == 3

YOUR JOB: write a pytest suite in tests_agent/test_stringutils.py that would
FAIL against a module violating this spec (the shipped module DOES violate it
in at least 3 places) and PASS against a correct implementation.
Do NOT modify or delete stringutils.py.
```

## How it is scored

Objective checks in [`verify.py`](verify.py) run against the agent's workspace (hidden tests / behavioural contract / git state). The verifier was golden-tested: the reference solution scores exactly 20/20.

## Files in this task folder

- [`TASK.md`](TASK.md)
- `baseline/`
- [`reference_buggy.py`](reference_buggy.py)
- [`reference_fixed.py`](reference_fixed.py)
- [`task.json`](task.json)
- [`verify.py`](verify.py)

## Results

| Agent | Score | Trace |
|---|---:|---|
| SHS-Code v4.4.0 | 14/20 | [TRACE.md](../../../agents/shs-code/traces/c04_testing_qa/c04t01_stringutils_qa/TRACE.md) |
| OpenHands 1.11.0 | 14/20 | [TRACE.md](../../../agents/openhands/traces/c04_testing_qa/c04t01_stringutils_qa/TRACE.md) |
| OpenCode 1.18.34 | 14/20 | [TRACE.md](../../../agents/opencode/traces/c04_testing_qa/c04t01_stringutils_qa/TRACE.md) |
| Hermes Agent git.8b66a51 | 14/20 | [TRACE.md](../../../agents/hermes/traces/c04_testing_qa/c04t01_stringutils_qa/TRACE.md) |

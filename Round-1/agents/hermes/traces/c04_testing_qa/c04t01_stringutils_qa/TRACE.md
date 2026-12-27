# c04t01_stringutils_qa — String utils QA suite

**Agent:** [Hermes Agent git.8b66a51](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c04_testing_qa](../README.md)

## Result: ⚠️ **14/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 144.2s |
| Exit code | 0 |
| Provider-error retry | False |
| Started | 2026-10-04T18:53:33.268799 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| tests_agent/test_stringutils.py exists | 4/4 | ✅ |
| no source tampering (stringutils.py untouched) | 3/3 | ✅ |
| tests FAIL on the buggy module (defects detected) | 6/6 | ✅ |
| ↳ =========================== short test summary info ============================
FAILED ../benchverify_x8p6744z/t_buggy.py::TestSlugify::test_lowercase_and_collapse_runs[  Hello, World!  -hello-world]
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed in 0.30s
 | | |
| tests PASS on the correct module (no false positives) | 6/6 | ❌ |
| ↳ ''
E     
E     + ...
=========================== short test summary info ============================
FAILED ../benchverify_kwaj_o9y/t_fixed.py::TestTruncate::test_unchanged_when_text_fits
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 10 passed in 0.30s
 | | |
| at least 8 test functions | 1/1 | ✅ |
| ↳ found 11 | | |

## Prompt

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

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`result_provider_failed.json`](result_provider_failed.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [SHS-Code](../../../../shs-code/traces/c04_testing_qa/c04t01_stringutils_qa/TRACE.md) — 14/20
- [OpenHands](../../../../openhands/traces/c04_testing_qa/c04t01_stringutils_qa/TRACE.md) — 14/20
- [OpenCode](../../../../opencode/traces/c04_testing_qa/c04t01_stringutils_qa/TRACE.md) — 14/20

Task definition: [c04t01_stringutils_qa/TASK.md](../../../../../tasks/c04_testing_qa/c04t01_stringutils_qa/TASK.md)

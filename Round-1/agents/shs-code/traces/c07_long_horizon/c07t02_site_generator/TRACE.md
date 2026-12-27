# c07t02_site_generator — Static site generator

**Agent:** [SHS-Code v4.4.0](../../../README.md) · **Round:** [Round-1](../../../../../README.md) · **Category:** [c07_long_horizon](../README.md)

## Result: ✅ **20/20**

| Field | Value |
|---|---|
| Model | agnes-3.0-flash |
| Duration | 102.1s |
| Exit code | 0 |
| Provider-error retry | True |
| Started | 2026-10-04T15:23:47.795834 |

## Checks

| Check | Points | Passed |
|---|---:|---|
| generator script exists (build.py) | 4/4 | ✅ |
| ↳ /home/z/my-project/bench_ws/shs-code/c07_long_horizon/c07t02_site_generator/build.py | | |
| HTML output produced | 4/4 | ✅ |
| ↳ /home/z/my-project/bench_ws/shs-code/c07_long_horizon/c07t02_site_generator/site | | |
| 4 HTML pages (3 docs + index) | 3/3 | ✅ |
| ↳ ['getting-started.html', 'index.html', 'faq.html', 'architecture.html'] | | |
| pages contain converted content (headings/paragraphs) | 3/3 | ✅ |
| index.html with navigation links | 3/3 | ✅ |
| titles rendered | 2/2 | ✅ |
| markdown sources intact | 1/1 | ✅ |

## Prompt

```text
Build the static site generator described in TASK.md in this directory. Plan, implement, RUN the generator, and verify the produced HTML before finishing. Keep docs/ untouched.
```

## Evidence in this folder

- [`prompt.txt`](prompt.txt)
- [`prompt1.txt`](prompt1.txt)
- [`result.json`](result.json)
- [`run.log`](run.log)
- [`verification.json`](verification.json)
- `workspace/` — the agent's actual output files

## Same task, other agents

- [OpenHands](../../../../openhands/traces/c07_long_horizon/c07t02_site_generator/TRACE.md) — 20/20
- [OpenCode](../../../../opencode/traces/c07_long_horizon/c07t02_site_generator/TRACE.md) — 20/20
- [Hermes Agent](../../../../hermes/traces/c07_long_horizon/c07t02_site_generator/TRACE.md) — 20/20

Task definition: [c07t02_site_generator/TASK.md](../../../../../tasks/c07_long_horizon/c07t02_site_generator/TASK.md)

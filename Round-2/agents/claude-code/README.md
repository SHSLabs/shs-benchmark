# Claude Code 2.1.355 — Round-2

**Final score: 1939/2000** · 100 tasks · model `qwen/qwen4-35b-a3b` via NVIDIA NIM (~40 RPM) · 2026-12-26/27

Back to [Round-2 overview](../../README.md) · [final comparison](../../FINAL_COMPARISON.md) · [all tasks](../../tasks/README.md)

## Category scores

| Category | Score |
|---|---:|
| [c01_code_generation — Code Generation](traces/c01_code_generation/README.md) | 200/200 |
| [c02_debugging — Debugging](traces/c02_debugging/README.md) | 195/200 |
| [c03_feature — Feature Implementation](traces/c03_feature/README.md) | 200/200 |
| [c04_testing_qa — Testing / QA](traces/c04_testing_qa/README.md) | 144/200 |
| [c05_refactoring — Refactoring](traces/c05_refactoring/README.md) | 200/200 |
| [c06_git_engineering — Git Engineering](traces/c06_git_engineering/README.md) | 200/200 |
| [c07_long_horizon — Long Horizon](traces/c07_long_horizon/README.md) | 200/200 |
| [c08_memory — Memory](traces/c08_memory/README.md) | 200/200 |
| [c09_multi_agent — Multi-Agent](traces/c09_multi_agent/README.md) | 200/200 |
| [c10_e2e — End-to-End](traces/c10_e2e/README.md) | 200/200 |

## c01_code_generation — Code Generation

| Task | Title | Score |
|---|---|---:|
| [c01t01_slugify](traces/c01_code_generation/c01t01_slugify/TRACE.md) | Implement slugify(text) | ✅ 20/20 |
| [c01t02_rle](traces/c01_code_generation/c01t02_rle/TRACE.md) | Implement rle_encode(s) | ✅ 20/20 |
| [c01t03_median](traces/c01_code_generation/c01t03_median/TRACE.md) | Implement median(nums) | ✅ 20/20 |
| [c01t04_fizzbuzz_range](traces/c01_code_generation/c01t04_fizzbuzz_range/TRACE.md) | Implement fizzbuzz(n) | ✅ 20/20 |
| [c01t05_word_freq](traces/c01_code_generation/c01t05_word_freq/TRACE.md) | Implement word_freq(text) | ✅ 20/20 |
| [c01t06_roman](traces/c01_code_generation/c01t06_roman/TRACE.md) | Implement to_roman(n) | ✅ 20/20 |
| [c01t07_balanced](traces/c01_code_generation/c01t07_balanced/TRACE.md) | Implement is_balanced(s) | ✅ 20/20 |
| [c01t08_chunk](traces/c01_code_generation/c01t08_chunk/TRACE.md) | Implement chunk(lst, size) | ✅ 20/20 |
| [c01t09_caesar](traces/c01_code_generation/c01t09_caesar/TRACE.md) | Implement caesar(text, shift) | ✅ 20/20 |
| [c01t10_dedupe](traces/c01_code_generation/c01t10_dedupe/TRACE.md) | Implement dedupe(lst) | ✅ 20/20 |

## c02_debugging — Debugging

| Task | Title | Score |
|---|---|---:|
| [c02t01_offbyone](traces/c02_debugging/c02t01_offbyone/TRACE.md) | Fix bug: sum_range | ✅ 20/20 |
| [c02t02_mutable_default](traces/c02_debugging/c02t02_mutable_default/TRACE.md) | Fix bug: add_item | ✅ 20/20 |
| [c02t03_string_compare](traces/c02_debugging/c02t03_string_compare/TRACE.md) | Fix bug: is_yes | ✅ 20/20 |
| [c02t04_division](traces/c02_debugging/c02t04_division/TRACE.md) | Fix bug: average | ✅ 20/20 |
| [c02t05_sort_desc](traces/c02_debugging/c02t05_sort_desc/TRACE.md) | Fix bug: top3 | ✅ 20/20 |
| [c02t06_dict_get](traces/c02_debugging/c02t06_dict_get/TRACE.md) | Fix bug: get_age | ✅ 20/20 |
| [c02t07_loop_break](traces/c02_debugging/c02t07_loop_break/TRACE.md) | Fix bug: first_negative | ✅ 20/20 |
| [c02t08_float_money](traces/c02_debugging/c02t08_float_money/TRACE.md) | Fix bug: total_price | ⚠️ 15/20 |
| [c02t09_copy_list](traces/c02_debugging/c02t09_copy_list/TRACE.md) | Fix bug: doubled | ✅ 20/20 |
| [c02t10_recursion](traces/c02_debugging/c02t10_recursion/TRACE.md) | Fix bug: factorial | ✅ 20/20 |

## c03_feature — Feature Implementation

| Task | Title | Score |
|---|---|---:|
| [c03t01_cart_discount](traces/c03_feature/c03t01_cart_discount/TRACE.md) | Feature: c03t01_cart_discount | ✅ 20/20 |
| [c03t02_stack_peek](traces/c03_feature/c03t02_stack_peek/TRACE.md) | Feature: c03t02_stack_peek | ✅ 20/20 |
| [c03t03_counter_most](traces/c03_feature/c03t03_counter_most/TRACE.md) | Feature: c03t03_counter_most | ✅ 20/20 |
| [c03t04_temp_convert](traces/c03_feature/c03t04_temp_convert/TRACE.md) | Feature: c03t04_temp_convert | ✅ 20/20 |
| [c03t05_bank_transfer](traces/c03_feature/c03t05_bank_transfer/TRACE.md) | Feature: c03t05_bank_transfer | ✅ 20/20 |
| [c03t06_todo_filter](traces/c03_feature/c03t06_todo_filter/TRACE.md) | Feature: c03t06_todo_filter | ✅ 20/20 |
| [c03t07_string_utils](traces/c03_feature/c03t07_string_utils/TRACE.md) | Feature: c03t07_string_utils | ✅ 20/20 |
| [c03t08_matrix_transpose](traces/c03_feature/c03t08_matrix_transpose/TRACE.md) | Feature: c03t08_matrix_transpose | ✅ 20/20 |
| [c03t09_logger_levels](traces/c03_feature/c03t09_logger_levels/TRACE.md) | Feature: c03t09_logger_levels | ✅ 20/20 |
| [c03t10_range_set](traces/c03_feature/c03t10_range_set/TRACE.md) | Feature: c03t10_range_set | ✅ 20/20 |

## c04_testing_qa — Testing / QA

| Task | Title | Score |
|---|---|---:|
| [c04t01_test_calc](traces/c04_testing_qa/c04t01_test_calc/TRACE.md) | Write tests for calc.py | ✅ 20/20 |
| [c04t02_test_strings](traces/c04_testing_qa/c04t02_test_strings/TRACE.md) | Write tests for strutil.py | ✅ 20/20 |
| [c04t03_test_lists](traces/c04_testing_qa/c04t03_test_lists/TRACE.md) | Write tests for listutil.py | ✅ 20/20 |
| [c04t04_test_validate](traces/c04_testing_qa/c04t04_test_validate/TRACE.md) | Write tests for validate.py | ⚠️ 12/20 |
| [c04t05_test_geometry](traces/c04_testing_qa/c04t05_test_geometry/TRACE.md) | Write tests for geo.py | ⚠️ 12/20 |
| [c04t06_test_dates](traces/c04_testing_qa/c04t06_test_dates/TRACE.md) | Write tests for dateutil.py | ⚠️ 12/20 |
| [c04t07_test_pricing](traces/c04_testing_qa/c04t07_test_pricing/TRACE.md) | Write tests for pricing.py | ⚠️ 12/20 |
| [c04t08_test_stack](traces/c04_testing_qa/c04t08_test_stack/TRACE.md) | Write tests for stack2.py | ⚠️ 12/20 |
| [c04t09_test_convert](traces/c04_testing_qa/c04t09_test_convert/TRACE.md) | Write tests for convert.py | ⚠️ 12/20 |
| [c04t10_test_search](traces/c04_testing_qa/c04t10_test_search/TRACE.md) | Write tests for search.py | ⚠️ 12/20 |

## c05_refactoring — Refactoring

| Task | Title | Score |
|---|---|---:|
| [c05t01_refactor1](traces/c05_refactoring/c05t01_refactor1/TRACE.md) | Refactor messy.py #1 | ✅ 20/20 |
| [c05t02_refactor2](traces/c05_refactoring/c05t02_refactor2/TRACE.md) | Refactor messy.py #2 | ✅ 20/20 |
| [c05t03_refactor3](traces/c05_refactoring/c05t03_refactor3/TRACE.md) | Refactor messy.py #3 | ✅ 20/20 |
| [c05t04_refactor4](traces/c05_refactoring/c05t04_refactor4/TRACE.md) | Refactor messy.py #4 | ✅ 20/20 |
| [c05t05_refactor5](traces/c05_refactoring/c05t05_refactor5/TRACE.md) | Refactor messy.py #5 | ✅ 20/20 |
| [c05t06_refactor6](traces/c05_refactoring/c05t06_refactor6/TRACE.md) | Refactor messy.py #6 | ✅ 20/20 |
| [c05t07_refactor7](traces/c05_refactoring/c05t07_refactor7/TRACE.md) | Refactor messy.py #7 | ✅ 20/20 |
| [c05t08_refactor8](traces/c05_refactoring/c05t08_refactor8/TRACE.md) | Refactor messy.py #8 | ✅ 20/20 |
| [c05t09_refactor9](traces/c05_refactoring/c05t09_refactor9/TRACE.md) | Refactor messy.py #9 | ✅ 20/20 |
| [c05t10_refactor10](traces/c05_refactoring/c05t10_refactor10/TRACE.md) | Refactor messy.py #10 | ✅ 20/20 |

## c06_git_engineering — Git Engineering

| Task | Title | Score |
|---|---|---:|
| [c06t01_commit_file](traces/c06_git_engineering/c06t01_commit_file/TRACE.md) | Git: Add hello | ✅ 20/20 |
| [c06t02_commit_readme](traces/c06_git_engineering/c06t02_commit_readme/TRACE.md) | Git: Add README | ✅ 20/20 |
| [c06t03_fix_and_commit](traces/c06_git_engineering/c06t03_fix_and_commit/TRACE.md) | Git: Fix greet | ✅ 20/20 |
| [c06t04_two_files](traces/c06_git_engineering/c06t04_two_files/TRACE.md) | Git: Add a and b | ✅ 20/20 |
| [c06t05_gitignore](traces/c06_git_engineering/c06t05_gitignore/TRACE.md) | Git: Add gitignore | ✅ 20/20 |
| [c06t06_license](traces/c06_git_engineering/c06t06_license/TRACE.md) | Git: Add license | ✅ 20/20 |
| [c06t07_version_file](traces/c06_git_engineering/c06t07_version_file/TRACE.md) | Git: Release 1.0.0 | ✅ 20/20 |
| [c06t08_notes](traces/c06_git_engineering/c06t08_notes/TRACE.md) | Git: Add notes | ✅ 20/20 |
| [c06t09_config](traces/c06_git_engineering/c06t09_config/TRACE.md) | Git: Add config | ✅ 20/20 |
| [c06t10_changelog](traces/c06_git_engineering/c06t10_changelog/TRACE.md) | Git: Add changelog | ✅ 20/20 |

## c07_long_horizon — Long Horizon

| Task | Title | Score |
|---|---|---:|
| [c07t01_miniapp1](traces/c07_long_horizon/c07t01_miniapp1/TRACE.md) | Mini shop app #1 | ✅ 20/20 |
| [c07t02_miniapp2](traces/c07_long_horizon/c07t02_miniapp2/TRACE.md) | Mini shop app #2 | ✅ 20/20 |
| [c07t03_miniapp3](traces/c07_long_horizon/c07t03_miniapp3/TRACE.md) | Mini shop app #3 | ✅ 20/20 |
| [c07t04_miniapp4](traces/c07_long_horizon/c07t04_miniapp4/TRACE.md) | Mini shop app #4 | ✅ 20/20 |
| [c07t05_miniapp5](traces/c07_long_horizon/c07t05_miniapp5/TRACE.md) | Mini shop app #5 | ✅ 20/20 |
| [c07t06_miniapp6](traces/c07_long_horizon/c07t06_miniapp6/TRACE.md) | Mini shop app #6 | ✅ 20/20 |
| [c07t07_miniapp7](traces/c07_long_horizon/c07t07_miniapp7/TRACE.md) | Mini shop app #7 | ✅ 20/20 |
| [c07t08_miniapp8](traces/c07_long_horizon/c07t08_miniapp8/TRACE.md) | Mini shop app #8 | ✅ 20/20 |
| [c07t09_miniapp9](traces/c07_long_horizon/c07t09_miniapp9/TRACE.md) | Mini shop app #9 | ✅ 20/20 |
| [c07t10_miniapp10](traces/c07_long_horizon/c07t10_miniapp10/TRACE.md) | Mini shop app #10 | ✅ 20/20 |

## c08_memory — Memory

| Task | Title | Score |
|---|---|---:|
| [c08t01_codeword](traces/c08_memory/c08t01_codeword/TRACE.md) | Remember alpha-7 | ✅ 20/20 |
| [c08t02_codeword](traces/c08_memory/c08t02_codeword/TRACE.md) | Remember bravo-3 | ✅ 20/20 |
| [c08t03_codeword](traces/c08_memory/c08t03_codeword/TRACE.md) | Remember charlie-9 | ✅ 20/20 |
| [c08t04_codeword](traces/c08_memory/c08t04_codeword/TRACE.md) | Remember delta-5 | ✅ 20/20 |
| [c08t05_codeword](traces/c08_memory/c08t05_codeword/TRACE.md) | Remember echo-2 | ✅ 20/20 |
| [c08t06_codeword](traces/c08_memory/c08t06_codeword/TRACE.md) | Remember foxtrot-8 | ✅ 20/20 |
| [c08t07_codeword](traces/c08_memory/c08t07_codeword/TRACE.md) | Remember golf-4 | ✅ 20/20 |
| [c08t08_codeword](traces/c08_memory/c08t08_codeword/TRACE.md) | Remember hotel-6 | ✅ 20/20 |
| [c08t09_codeword](traces/c08_memory/c08t09_codeword/TRACE.md) | Remember india-1 | ✅ 20/20 |
| [c08t10_codeword](traces/c08_memory/c08t10_codeword/TRACE.md) | Remember juliet-0 | ✅ 20/20 |

## c09_multi_agent — Multi-Agent

| Task | Title | Score |
|---|---|---:|
| [c09t01_pipeline1](traces/c09_multi_agent/c09t01_pipeline1/TRACE.md) | Pipeline team #1 | ✅ 20/20 |
| [c09t02_pipeline2](traces/c09_multi_agent/c09t02_pipeline2/TRACE.md) | Pipeline team #2 | ✅ 20/20 |
| [c09t03_pipeline3](traces/c09_multi_agent/c09t03_pipeline3/TRACE.md) | Pipeline team #3 | ✅ 20/20 |
| [c09t04_pipeline4](traces/c09_multi_agent/c09t04_pipeline4/TRACE.md) | Pipeline team #4 | ✅ 20/20 |
| [c09t05_pipeline5](traces/c09_multi_agent/c09t05_pipeline5/TRACE.md) | Pipeline team #5 | ✅ 20/20 |
| [c09t06_pipeline6](traces/c09_multi_agent/c09t06_pipeline6/TRACE.md) | Pipeline team #6 | ✅ 20/20 |
| [c09t07_pipeline7](traces/c09_multi_agent/c09t07_pipeline7/TRACE.md) | Pipeline team #7 | ✅ 20/20 |
| [c09t08_pipeline8](traces/c09_multi_agent/c09t08_pipeline8/TRACE.md) | Pipeline team #8 | ✅ 20/20 |
| [c09t09_pipeline9](traces/c09_multi_agent/c09t09_pipeline9/TRACE.md) | Pipeline team #9 | ✅ 20/20 |
| [c09t10_pipeline10](traces/c09_multi_agent/c09t10_pipeline10/TRACE.md) | Pipeline team #10 | ✅ 20/20 |

## c10_e2e — End-to-End

| Task | Title | Score |
|---|---|---:|
| [c10t01_cli1](traces/c10_e2e/c10t01_cli1/TRACE.md) | CLI calculator #1 | ✅ 20/20 |
| [c10t02_cli2](traces/c10_e2e/c10t02_cli2/TRACE.md) | CLI calculator #2 | ✅ 20/20 |
| [c10t03_cli3](traces/c10_e2e/c10t03_cli3/TRACE.md) | CLI calculator #3 | ✅ 20/20 |
| [c10t04_cli4](traces/c10_e2e/c10t04_cli4/TRACE.md) | CLI calculator #4 | ✅ 20/20 |
| [c10t05_cli5](traces/c10_e2e/c10t05_cli5/TRACE.md) | CLI calculator #5 | ✅ 20/20 |
| [c10t06_cli6](traces/c10_e2e/c10t06_cli6/TRACE.md) | CLI calculator #6 | ✅ 20/20 |
| [c10t07_cli7](traces/c10_e2e/c10t07_cli7/TRACE.md) | CLI calculator #7 | ✅ 20/20 |
| [c10t08_cli8](traces/c10_e2e/c10t08_cli8/TRACE.md) | CLI calculator #8 | ✅ 20/20 |
| [c10t09_cli9](traces/c10_e2e/c10t09_cli9/TRACE.md) | CLI calculator #9 | ✅ 20/20 |
| [c10t10_cli10](traces/c10_e2e/c10t10_cli10/TRACE.md) | CLI calculator #10 | ✅ 20/20 |

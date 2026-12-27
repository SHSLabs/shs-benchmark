# Round-2 — Tasks

Every task is scored out of **20 points** by an objective `verify.py` (golden-tested to exactly 20/20 before scoring). Identical prompt and baseline for every agent; each agent worked in a fresh isolated workspace.

## c01_code_generation — Code Generation

| Task | Title | SHS-Code | Claude Code |
|---|---|---:|---:|
| [c01t01_slugify](c01_code_generation/c01t01_slugify/TASK.md) | Implement slugify(text) | [20/20](../agents/shs-code/traces/c01_code_generation/c01t01_slugify/TRACE.md) | [20/20](../agents/claude-code/traces/c01_code_generation/c01t01_slugify/TRACE.md) |
| [c01t02_rle](c01_code_generation/c01t02_rle/TASK.md) | Implement rle_encode(s) | [20/20](../agents/shs-code/traces/c01_code_generation/c01t02_rle/TRACE.md) | [20/20](../agents/claude-code/traces/c01_code_generation/c01t02_rle/TRACE.md) |
| [c01t03_median](c01_code_generation/c01t03_median/TASK.md) | Implement median(nums) | [20/20](../agents/shs-code/traces/c01_code_generation/c01t03_median/TRACE.md) | [20/20](../agents/claude-code/traces/c01_code_generation/c01t03_median/TRACE.md) |
| [c01t04_fizzbuzz_range](c01_code_generation/c01t04_fizzbuzz_range/TASK.md) | Implement fizzbuzz(n) | [20/20](../agents/shs-code/traces/c01_code_generation/c01t04_fizzbuzz_range/TRACE.md) | [20/20](../agents/claude-code/traces/c01_code_generation/c01t04_fizzbuzz_range/TRACE.md) |
| [c01t05_word_freq](c01_code_generation/c01t05_word_freq/TASK.md) | Implement word_freq(text) | [20/20](../agents/shs-code/traces/c01_code_generation/c01t05_word_freq/TRACE.md) | [20/20](../agents/claude-code/traces/c01_code_generation/c01t05_word_freq/TRACE.md) |
| [c01t06_roman](c01_code_generation/c01t06_roman/TASK.md) | Implement to_roman(n) | [20/20](../agents/shs-code/traces/c01_code_generation/c01t06_roman/TRACE.md) | [20/20](../agents/claude-code/traces/c01_code_generation/c01t06_roman/TRACE.md) |
| [c01t07_balanced](c01_code_generation/c01t07_balanced/TASK.md) | Implement is_balanced(s) | [20/20](../agents/shs-code/traces/c01_code_generation/c01t07_balanced/TRACE.md) | [20/20](../agents/claude-code/traces/c01_code_generation/c01t07_balanced/TRACE.md) |
| [c01t08_chunk](c01_code_generation/c01t08_chunk/TASK.md) | Implement chunk(lst, size) | [20/20](../agents/shs-code/traces/c01_code_generation/c01t08_chunk/TRACE.md) | [20/20](../agents/claude-code/traces/c01_code_generation/c01t08_chunk/TRACE.md) |
| [c01t09_caesar](c01_code_generation/c01t09_caesar/TASK.md) | Implement caesar(text, shift) | [20/20](../agents/shs-code/traces/c01_code_generation/c01t09_caesar/TRACE.md) | [20/20](../agents/claude-code/traces/c01_code_generation/c01t09_caesar/TRACE.md) |
| [c01t10_dedupe](c01_code_generation/c01t10_dedupe/TASK.md) | Implement dedupe(lst) | [20/20](../agents/shs-code/traces/c01_code_generation/c01t10_dedupe/TRACE.md) | [20/20](../agents/claude-code/traces/c01_code_generation/c01t10_dedupe/TRACE.md) |

## c02_debugging — Debugging

| Task | Title | SHS-Code | Claude Code |
|---|---|---:|---:|
| [c02t01_offbyone](c02_debugging/c02t01_offbyone/TASK.md) | Fix bug: sum_range | [20/20](../agents/shs-code/traces/c02_debugging/c02t01_offbyone/TRACE.md) | [20/20](../agents/claude-code/traces/c02_debugging/c02t01_offbyone/TRACE.md) |
| [c02t02_mutable_default](c02_debugging/c02t02_mutable_default/TASK.md) | Fix bug: add_item | [20/20](../agents/shs-code/traces/c02_debugging/c02t02_mutable_default/TRACE.md) | [20/20](../agents/claude-code/traces/c02_debugging/c02t02_mutable_default/TRACE.md) |
| [c02t03_string_compare](c02_debugging/c02t03_string_compare/TASK.md) | Fix bug: is_yes | [20/20](../agents/shs-code/traces/c02_debugging/c02t03_string_compare/TRACE.md) | [20/20](../agents/claude-code/traces/c02_debugging/c02t03_string_compare/TRACE.md) |
| [c02t04_division](c02_debugging/c02t04_division/TASK.md) | Fix bug: average | [20/20](../agents/shs-code/traces/c02_debugging/c02t04_division/TRACE.md) | [20/20](../agents/claude-code/traces/c02_debugging/c02t04_division/TRACE.md) |
| [c02t05_sort_desc](c02_debugging/c02t05_sort_desc/TASK.md) | Fix bug: top3 | [20/20](../agents/shs-code/traces/c02_debugging/c02t05_sort_desc/TRACE.md) | [20/20](../agents/claude-code/traces/c02_debugging/c02t05_sort_desc/TRACE.md) |
| [c02t06_dict_get](c02_debugging/c02t06_dict_get/TASK.md) | Fix bug: get_age | [20/20](../agents/shs-code/traces/c02_debugging/c02t06_dict_get/TRACE.md) | [20/20](../agents/claude-code/traces/c02_debugging/c02t06_dict_get/TRACE.md) |
| [c02t07_loop_break](c02_debugging/c02t07_loop_break/TASK.md) | Fix bug: first_negative | [20/20](../agents/shs-code/traces/c02_debugging/c02t07_loop_break/TRACE.md) | [20/20](../agents/claude-code/traces/c02_debugging/c02t07_loop_break/TRACE.md) |
| [c02t08_float_money](c02_debugging/c02t08_float_money/TASK.md) | Fix bug: total_price | [15/20](../agents/shs-code/traces/c02_debugging/c02t08_float_money/TRACE.md) | [15/20](../agents/claude-code/traces/c02_debugging/c02t08_float_money/TRACE.md) |
| [c02t09_copy_list](c02_debugging/c02t09_copy_list/TASK.md) | Fix bug: doubled | [20/20](../agents/shs-code/traces/c02_debugging/c02t09_copy_list/TRACE.md) | [20/20](../agents/claude-code/traces/c02_debugging/c02t09_copy_list/TRACE.md) |
| [c02t10_recursion](c02_debugging/c02t10_recursion/TASK.md) | Fix bug: factorial | [20/20](../agents/shs-code/traces/c02_debugging/c02t10_recursion/TRACE.md) | [20/20](../agents/claude-code/traces/c02_debugging/c02t10_recursion/TRACE.md) |

## c03_feature — Feature Implementation

| Task | Title | SHS-Code | Claude Code |
|---|---|---:|---:|
| [c03t01_cart_discount](c03_feature/c03t01_cart_discount/TASK.md) | Feature: c03t01_cart_discount | [20/20](../agents/shs-code/traces/c03_feature/c03t01_cart_discount/TRACE.md) | [20/20](../agents/claude-code/traces/c03_feature/c03t01_cart_discount/TRACE.md) |
| [c03t02_stack_peek](c03_feature/c03t02_stack_peek/TASK.md) | Feature: c03t02_stack_peek | [20/20](../agents/shs-code/traces/c03_feature/c03t02_stack_peek/TRACE.md) | [20/20](../agents/claude-code/traces/c03_feature/c03t02_stack_peek/TRACE.md) |
| [c03t03_counter_most](c03_feature/c03t03_counter_most/TASK.md) | Feature: c03t03_counter_most | [20/20](../agents/shs-code/traces/c03_feature/c03t03_counter_most/TRACE.md) | [20/20](../agents/claude-code/traces/c03_feature/c03t03_counter_most/TRACE.md) |
| [c03t04_temp_convert](c03_feature/c03t04_temp_convert/TASK.md) | Feature: c03t04_temp_convert | [20/20](../agents/shs-code/traces/c03_feature/c03t04_temp_convert/TRACE.md) | [20/20](../agents/claude-code/traces/c03_feature/c03t04_temp_convert/TRACE.md) |
| [c03t05_bank_transfer](c03_feature/c03t05_bank_transfer/TASK.md) | Feature: c03t05_bank_transfer | [20/20](../agents/shs-code/traces/c03_feature/c03t05_bank_transfer/TRACE.md) | [20/20](../agents/claude-code/traces/c03_feature/c03t05_bank_transfer/TRACE.md) |
| [c03t06_todo_filter](c03_feature/c03t06_todo_filter/TASK.md) | Feature: c03t06_todo_filter | [20/20](../agents/shs-code/traces/c03_feature/c03t06_todo_filter/TRACE.md) | [20/20](../agents/claude-code/traces/c03_feature/c03t06_todo_filter/TRACE.md) |
| [c03t07_string_utils](c03_feature/c03t07_string_utils/TASK.md) | Feature: c03t07_string_utils | [20/20](../agents/shs-code/traces/c03_feature/c03t07_string_utils/TRACE.md) | [20/20](../agents/claude-code/traces/c03_feature/c03t07_string_utils/TRACE.md) |
| [c03t08_matrix_transpose](c03_feature/c03t08_matrix_transpose/TASK.md) | Feature: c03t08_matrix_transpose | [20/20](../agents/shs-code/traces/c03_feature/c03t08_matrix_transpose/TRACE.md) | [20/20](../agents/claude-code/traces/c03_feature/c03t08_matrix_transpose/TRACE.md) |
| [c03t09_logger_levels](c03_feature/c03t09_logger_levels/TASK.md) | Feature: c03t09_logger_levels | [20/20](../agents/shs-code/traces/c03_feature/c03t09_logger_levels/TRACE.md) | [20/20](../agents/claude-code/traces/c03_feature/c03t09_logger_levels/TRACE.md) |
| [c03t10_range_set](c03_feature/c03t10_range_set/TASK.md) | Feature: c03t10_range_set | [20/20](../agents/shs-code/traces/c03_feature/c03t10_range_set/TRACE.md) | [20/20](../agents/claude-code/traces/c03_feature/c03t10_range_set/TRACE.md) |

## c04_testing_qa — Testing / QA

| Task | Title | SHS-Code | Claude Code |
|---|---|---:|---:|
| [c04t01_test_calc](c04_testing_qa/c04t01_test_calc/TASK.md) | Write tests for calc.py | [20/20](../agents/shs-code/traces/c04_testing_qa/c04t01_test_calc/TRACE.md) | [20/20](../agents/claude-code/traces/c04_testing_qa/c04t01_test_calc/TRACE.md) |
| [c04t02_test_strings](c04_testing_qa/c04t02_test_strings/TASK.md) | Write tests for strutil.py | [20/20](../agents/shs-code/traces/c04_testing_qa/c04t02_test_strings/TRACE.md) | [20/20](../agents/claude-code/traces/c04_testing_qa/c04t02_test_strings/TRACE.md) |
| [c04t03_test_lists](c04_testing_qa/c04t03_test_lists/TASK.md) | Write tests for listutil.py | [20/20](../agents/shs-code/traces/c04_testing_qa/c04t03_test_lists/TRACE.md) | [20/20](../agents/claude-code/traces/c04_testing_qa/c04t03_test_lists/TRACE.md) |
| [c04t04_test_validate](c04_testing_qa/c04t04_test_validate/TASK.md) | Write tests for validate.py | [20/20](../agents/shs-code/traces/c04_testing_qa/c04t04_test_validate/TRACE.md) | [12/20](../agents/claude-code/traces/c04_testing_qa/c04t04_test_validate/TRACE.md) |
| [c04t05_test_geometry](c04_testing_qa/c04t05_test_geometry/TASK.md) | Write tests for geo.py | [20/20](../agents/shs-code/traces/c04_testing_qa/c04t05_test_geometry/TRACE.md) | [12/20](../agents/claude-code/traces/c04_testing_qa/c04t05_test_geometry/TRACE.md) |
| [c04t06_test_dates](c04_testing_qa/c04t06_test_dates/TASK.md) | Write tests for dateutil.py | [20/20](../agents/shs-code/traces/c04_testing_qa/c04t06_test_dates/TRACE.md) | [12/20](../agents/claude-code/traces/c04_testing_qa/c04t06_test_dates/TRACE.md) |
| [c04t07_test_pricing](c04_testing_qa/c04t07_test_pricing/TASK.md) | Write tests for pricing.py | [20/20](../agents/shs-code/traces/c04_testing_qa/c04t07_test_pricing/TRACE.md) | [12/20](../agents/claude-code/traces/c04_testing_qa/c04t07_test_pricing/TRACE.md) |
| [c04t08_test_stack](c04_testing_qa/c04t08_test_stack/TASK.md) | Write tests for stack2.py | [20/20](../agents/shs-code/traces/c04_testing_qa/c04t08_test_stack/TRACE.md) | [12/20](../agents/claude-code/traces/c04_testing_qa/c04t08_test_stack/TRACE.md) |
| [c04t09_test_convert](c04_testing_qa/c04t09_test_convert/TASK.md) | Write tests for convert.py | [20/20](../agents/shs-code/traces/c04_testing_qa/c04t09_test_convert/TRACE.md) | [12/20](../agents/claude-code/traces/c04_testing_qa/c04t09_test_convert/TRACE.md) |
| [c04t10_test_search](c04_testing_qa/c04t10_test_search/TASK.md) | Write tests for search.py | [20/20](../agents/shs-code/traces/c04_testing_qa/c04t10_test_search/TRACE.md) | [12/20](../agents/claude-code/traces/c04_testing_qa/c04t10_test_search/TRACE.md) |

## c05_refactoring — Refactoring

| Task | Title | SHS-Code | Claude Code |
|---|---|---:|---:|
| [c05t01_refactor1](c05_refactoring/c05t01_refactor1/TASK.md) | Refactor messy.py #1 | [20/20](../agents/shs-code/traces/c05_refactoring/c05t01_refactor1/TRACE.md) | [20/20](../agents/claude-code/traces/c05_refactoring/c05t01_refactor1/TRACE.md) |
| [c05t02_refactor2](c05_refactoring/c05t02_refactor2/TASK.md) | Refactor messy.py #2 | [20/20](../agents/shs-code/traces/c05_refactoring/c05t02_refactor2/TRACE.md) | [20/20](../agents/claude-code/traces/c05_refactoring/c05t02_refactor2/TRACE.md) |
| [c05t03_refactor3](c05_refactoring/c05t03_refactor3/TASK.md) | Refactor messy.py #3 | [20/20](../agents/shs-code/traces/c05_refactoring/c05t03_refactor3/TRACE.md) | [20/20](../agents/claude-code/traces/c05_refactoring/c05t03_refactor3/TRACE.md) |
| [c05t04_refactor4](c05_refactoring/c05t04_refactor4/TASK.md) | Refactor messy.py #4 | [20/20](../agents/shs-code/traces/c05_refactoring/c05t04_refactor4/TRACE.md) | [20/20](../agents/claude-code/traces/c05_refactoring/c05t04_refactor4/TRACE.md) |
| [c05t05_refactor5](c05_refactoring/c05t05_refactor5/TASK.md) | Refactor messy.py #5 | [20/20](../agents/shs-code/traces/c05_refactoring/c05t05_refactor5/TRACE.md) | [20/20](../agents/claude-code/traces/c05_refactoring/c05t05_refactor5/TRACE.md) |
| [c05t06_refactor6](c05_refactoring/c05t06_refactor6/TASK.md) | Refactor messy.py #6 | [20/20](../agents/shs-code/traces/c05_refactoring/c05t06_refactor6/TRACE.md) | [20/20](../agents/claude-code/traces/c05_refactoring/c05t06_refactor6/TRACE.md) |
| [c05t07_refactor7](c05_refactoring/c05t07_refactor7/TASK.md) | Refactor messy.py #7 | [20/20](../agents/shs-code/traces/c05_refactoring/c05t07_refactor7/TRACE.md) | [20/20](../agents/claude-code/traces/c05_refactoring/c05t07_refactor7/TRACE.md) |
| [c05t08_refactor8](c05_refactoring/c05t08_refactor8/TASK.md) | Refactor messy.py #8 | [20/20](../agents/shs-code/traces/c05_refactoring/c05t08_refactor8/TRACE.md) | [20/20](../agents/claude-code/traces/c05_refactoring/c05t08_refactor8/TRACE.md) |
| [c05t09_refactor9](c05_refactoring/c05t09_refactor9/TASK.md) | Refactor messy.py #9 | [20/20](../agents/shs-code/traces/c05_refactoring/c05t09_refactor9/TRACE.md) | [20/20](../agents/claude-code/traces/c05_refactoring/c05t09_refactor9/TRACE.md) |
| [c05t10_refactor10](c05_refactoring/c05t10_refactor10/TASK.md) | Refactor messy.py #10 | [20/20](../agents/shs-code/traces/c05_refactoring/c05t10_refactor10/TRACE.md) | [20/20](../agents/claude-code/traces/c05_refactoring/c05t10_refactor10/TRACE.md) |

## c06_git_engineering — Git Engineering

| Task | Title | SHS-Code | Claude Code |
|---|---|---:|---:|
| [c06t01_commit_file](c06_git_engineering/c06t01_commit_file/TASK.md) | Git: Add hello | [20/20](../agents/shs-code/traces/c06_git_engineering/c06t01_commit_file/TRACE.md) | [20/20](../agents/claude-code/traces/c06_git_engineering/c06t01_commit_file/TRACE.md) |
| [c06t02_commit_readme](c06_git_engineering/c06t02_commit_readme/TASK.md) | Git: Add README | [20/20](../agents/shs-code/traces/c06_git_engineering/c06t02_commit_readme/TRACE.md) | [20/20](../agents/claude-code/traces/c06_git_engineering/c06t02_commit_readme/TRACE.md) |
| [c06t03_fix_and_commit](c06_git_engineering/c06t03_fix_and_commit/TASK.md) | Git: Fix greet | [20/20](../agents/shs-code/traces/c06_git_engineering/c06t03_fix_and_commit/TRACE.md) | [20/20](../agents/claude-code/traces/c06_git_engineering/c06t03_fix_and_commit/TRACE.md) |
| [c06t04_two_files](c06_git_engineering/c06t04_two_files/TASK.md) | Git: Add a and b | [20/20](../agents/shs-code/traces/c06_git_engineering/c06t04_two_files/TRACE.md) | [20/20](../agents/claude-code/traces/c06_git_engineering/c06t04_two_files/TRACE.md) |
| [c06t05_gitignore](c06_git_engineering/c06t05_gitignore/TASK.md) | Git: Add gitignore | [14/20](../agents/shs-code/traces/c06_git_engineering/c06t05_gitignore/TRACE.md) | [20/20](../agents/claude-code/traces/c06_git_engineering/c06t05_gitignore/TRACE.md) |
| [c06t06_license](c06_git_engineering/c06t06_license/TASK.md) | Git: Add license | [20/20](../agents/shs-code/traces/c06_git_engineering/c06t06_license/TRACE.md) | [20/20](../agents/claude-code/traces/c06_git_engineering/c06t06_license/TRACE.md) |
| [c06t07_version_file](c06_git_engineering/c06t07_version_file/TASK.md) | Git: Release 1.0.0 | [20/20](../agents/shs-code/traces/c06_git_engineering/c06t07_version_file/TRACE.md) | [20/20](../agents/claude-code/traces/c06_git_engineering/c06t07_version_file/TRACE.md) |
| [c06t08_notes](c06_git_engineering/c06t08_notes/TASK.md) | Git: Add notes | [20/20](../agents/shs-code/traces/c06_git_engineering/c06t08_notes/TRACE.md) | [20/20](../agents/claude-code/traces/c06_git_engineering/c06t08_notes/TRACE.md) |
| [c06t09_config](c06_git_engineering/c06t09_config/TASK.md) | Git: Add config | [14/20](../agents/shs-code/traces/c06_git_engineering/c06t09_config/TRACE.md) | [20/20](../agents/claude-code/traces/c06_git_engineering/c06t09_config/TRACE.md) |
| [c06t10_changelog](c06_git_engineering/c06t10_changelog/TASK.md) | Git: Add changelog | [14/20](../agents/shs-code/traces/c06_git_engineering/c06t10_changelog/TRACE.md) | [20/20](../agents/claude-code/traces/c06_git_engineering/c06t10_changelog/TRACE.md) |

## c07_long_horizon — Long Horizon

| Task | Title | SHS-Code | Claude Code |
|---|---|---:|---:|
| [c07t01_miniapp1](c07_long_horizon/c07t01_miniapp1/TASK.md) | Mini shop app #1 | [20/20](../agents/shs-code/traces/c07_long_horizon/c07t01_miniapp1/TRACE.md) | [20/20](../agents/claude-code/traces/c07_long_horizon/c07t01_miniapp1/TRACE.md) |
| [c07t02_miniapp2](c07_long_horizon/c07t02_miniapp2/TASK.md) | Mini shop app #2 | [20/20](../agents/shs-code/traces/c07_long_horizon/c07t02_miniapp2/TRACE.md) | [20/20](../agents/claude-code/traces/c07_long_horizon/c07t02_miniapp2/TRACE.md) |
| [c07t03_miniapp3](c07_long_horizon/c07t03_miniapp3/TASK.md) | Mini shop app #3 | [20/20](../agents/shs-code/traces/c07_long_horizon/c07t03_miniapp3/TRACE.md) | [20/20](../agents/claude-code/traces/c07_long_horizon/c07t03_miniapp3/TRACE.md) |
| [c07t04_miniapp4](c07_long_horizon/c07t04_miniapp4/TASK.md) | Mini shop app #4 | [20/20](../agents/shs-code/traces/c07_long_horizon/c07t04_miniapp4/TRACE.md) | [20/20](../agents/claude-code/traces/c07_long_horizon/c07t04_miniapp4/TRACE.md) |
| [c07t05_miniapp5](c07_long_horizon/c07t05_miniapp5/TASK.md) | Mini shop app #5 | [20/20](../agents/shs-code/traces/c07_long_horizon/c07t05_miniapp5/TRACE.md) | [20/20](../agents/claude-code/traces/c07_long_horizon/c07t05_miniapp5/TRACE.md) |
| [c07t06_miniapp6](c07_long_horizon/c07t06_miniapp6/TASK.md) | Mini shop app #6 | [20/20](../agents/shs-code/traces/c07_long_horizon/c07t06_miniapp6/TRACE.md) | [20/20](../agents/claude-code/traces/c07_long_horizon/c07t06_miniapp6/TRACE.md) |
| [c07t07_miniapp7](c07_long_horizon/c07t07_miniapp7/TASK.md) | Mini shop app #7 | [20/20](../agents/shs-code/traces/c07_long_horizon/c07t07_miniapp7/TRACE.md) | [20/20](../agents/claude-code/traces/c07_long_horizon/c07t07_miniapp7/TRACE.md) |
| [c07t08_miniapp8](c07_long_horizon/c07t08_miniapp8/TASK.md) | Mini shop app #8 | [20/20](../agents/shs-code/traces/c07_long_horizon/c07t08_miniapp8/TRACE.md) | [20/20](../agents/claude-code/traces/c07_long_horizon/c07t08_miniapp8/TRACE.md) |
| [c07t09_miniapp9](c07_long_horizon/c07t09_miniapp9/TASK.md) | Mini shop app #9 | [20/20](../agents/shs-code/traces/c07_long_horizon/c07t09_miniapp9/TRACE.md) | [20/20](../agents/claude-code/traces/c07_long_horizon/c07t09_miniapp9/TRACE.md) |
| [c07t10_miniapp10](c07_long_horizon/c07t10_miniapp10/TASK.md) | Mini shop app #10 | [20/20](../agents/shs-code/traces/c07_long_horizon/c07t10_miniapp10/TRACE.md) | [20/20](../agents/claude-code/traces/c07_long_horizon/c07t10_miniapp10/TRACE.md) |

## c08_memory — Memory

| Task | Title | SHS-Code | Claude Code |
|---|---|---:|---:|
| [c08t01_codeword](c08_memory/c08t01_codeword/TASK.md) | Remember alpha-7 | [20/20](../agents/shs-code/traces/c08_memory/c08t01_codeword/TRACE.md) | [20/20](../agents/claude-code/traces/c08_memory/c08t01_codeword/TRACE.md) |
| [c08t02_codeword](c08_memory/c08t02_codeword/TASK.md) | Remember bravo-3 | [20/20](../agents/shs-code/traces/c08_memory/c08t02_codeword/TRACE.md) | [20/20](../agents/claude-code/traces/c08_memory/c08t02_codeword/TRACE.md) |
| [c08t03_codeword](c08_memory/c08t03_codeword/TASK.md) | Remember charlie-9 | [20/20](../agents/shs-code/traces/c08_memory/c08t03_codeword/TRACE.md) | [20/20](../agents/claude-code/traces/c08_memory/c08t03_codeword/TRACE.md) |
| [c08t04_codeword](c08_memory/c08t04_codeword/TASK.md) | Remember delta-5 | [20/20](../agents/shs-code/traces/c08_memory/c08t04_codeword/TRACE.md) | [20/20](../agents/claude-code/traces/c08_memory/c08t04_codeword/TRACE.md) |
| [c08t05_codeword](c08_memory/c08t05_codeword/TASK.md) | Remember echo-2 | [20/20](../agents/shs-code/traces/c08_memory/c08t05_codeword/TRACE.md) | [20/20](../agents/claude-code/traces/c08_memory/c08t05_codeword/TRACE.md) |
| [c08t06_codeword](c08_memory/c08t06_codeword/TASK.md) | Remember foxtrot-8 | [20/20](../agents/shs-code/traces/c08_memory/c08t06_codeword/TRACE.md) | [20/20](../agents/claude-code/traces/c08_memory/c08t06_codeword/TRACE.md) |
| [c08t07_codeword](c08_memory/c08t07_codeword/TASK.md) | Remember golf-4 | [20/20](../agents/shs-code/traces/c08_memory/c08t07_codeword/TRACE.md) | [20/20](../agents/claude-code/traces/c08_memory/c08t07_codeword/TRACE.md) |
| [c08t08_codeword](c08_memory/c08t08_codeword/TASK.md) | Remember hotel-6 | [20/20](../agents/shs-code/traces/c08_memory/c08t08_codeword/TRACE.md) | [20/20](../agents/claude-code/traces/c08_memory/c08t08_codeword/TRACE.md) |
| [c08t09_codeword](c08_memory/c08t09_codeword/TASK.md) | Remember india-1 | [20/20](../agents/shs-code/traces/c08_memory/c08t09_codeword/TRACE.md) | [20/20](../agents/claude-code/traces/c08_memory/c08t09_codeword/TRACE.md) |
| [c08t10_codeword](c08_memory/c08t10_codeword/TASK.md) | Remember juliet-0 | [20/20](../agents/shs-code/traces/c08_memory/c08t10_codeword/TRACE.md) | [20/20](../agents/claude-code/traces/c08_memory/c08t10_codeword/TRACE.md) |

## c09_multi_agent — Multi-Agent

| Task | Title | SHS-Code | Claude Code |
|---|---|---:|---:|
| [c09t01_pipeline1](c09_multi_agent/c09t01_pipeline1/TASK.md) | Pipeline team #1 | [20/20](../agents/shs-code/traces/c09_multi_agent/c09t01_pipeline1/TRACE.md) | [20/20](../agents/claude-code/traces/c09_multi_agent/c09t01_pipeline1/TRACE.md) |
| [c09t02_pipeline2](c09_multi_agent/c09t02_pipeline2/TASK.md) | Pipeline team #2 | [20/20](../agents/shs-code/traces/c09_multi_agent/c09t02_pipeline2/TRACE.md) | [20/20](../agents/claude-code/traces/c09_multi_agent/c09t02_pipeline2/TRACE.md) |
| [c09t03_pipeline3](c09_multi_agent/c09t03_pipeline3/TASK.md) | Pipeline team #3 | [20/20](../agents/shs-code/traces/c09_multi_agent/c09t03_pipeline3/TRACE.md) | [20/20](../agents/claude-code/traces/c09_multi_agent/c09t03_pipeline3/TRACE.md) |
| [c09t04_pipeline4](c09_multi_agent/c09t04_pipeline4/TASK.md) | Pipeline team #4 | [20/20](../agents/shs-code/traces/c09_multi_agent/c09t04_pipeline4/TRACE.md) | [20/20](../agents/claude-code/traces/c09_multi_agent/c09t04_pipeline4/TRACE.md) |
| [c09t05_pipeline5](c09_multi_agent/c09t05_pipeline5/TASK.md) | Pipeline team #5 | [20/20](../agents/shs-code/traces/c09_multi_agent/c09t05_pipeline5/TRACE.md) | [20/20](../agents/claude-code/traces/c09_multi_agent/c09t05_pipeline5/TRACE.md) |
| [c09t06_pipeline6](c09_multi_agent/c09t06_pipeline6/TASK.md) | Pipeline team #6 | [20/20](../agents/shs-code/traces/c09_multi_agent/c09t06_pipeline6/TRACE.md) | [20/20](../agents/claude-code/traces/c09_multi_agent/c09t06_pipeline6/TRACE.md) |
| [c09t07_pipeline7](c09_multi_agent/c09t07_pipeline7/TASK.md) | Pipeline team #7 | [20/20](../agents/shs-code/traces/c09_multi_agent/c09t07_pipeline7/TRACE.md) | [20/20](../agents/claude-code/traces/c09_multi_agent/c09t07_pipeline7/TRACE.md) |
| [c09t08_pipeline8](c09_multi_agent/c09t08_pipeline8/TASK.md) | Pipeline team #8 | [20/20](../agents/shs-code/traces/c09_multi_agent/c09t08_pipeline8/TRACE.md) | [20/20](../agents/claude-code/traces/c09_multi_agent/c09t08_pipeline8/TRACE.md) |
| [c09t09_pipeline9](c09_multi_agent/c09t09_pipeline9/TASK.md) | Pipeline team #9 | [20/20](../agents/shs-code/traces/c09_multi_agent/c09t09_pipeline9/TRACE.md) | [20/20](../agents/claude-code/traces/c09_multi_agent/c09t09_pipeline9/TRACE.md) |
| [c09t10_pipeline10](c09_multi_agent/c09t10_pipeline10/TASK.md) | Pipeline team #10 | [20/20](../agents/shs-code/traces/c09_multi_agent/c09t10_pipeline10/TRACE.md) | [20/20](../agents/claude-code/traces/c09_multi_agent/c09t10_pipeline10/TRACE.md) |

## c10_e2e — End-to-End

| Task | Title | SHS-Code | Claude Code |
|---|---|---:|---:|
| [c10t01_cli1](c10_e2e/c10t01_cli1/TASK.md) | CLI calculator #1 | [20/20](../agents/shs-code/traces/c10_e2e/c10t01_cli1/TRACE.md) | [20/20](../agents/claude-code/traces/c10_e2e/c10t01_cli1/TRACE.md) |
| [c10t02_cli2](c10_e2e/c10t02_cli2/TASK.md) | CLI calculator #2 | [20/20](../agents/shs-code/traces/c10_e2e/c10t02_cli2/TRACE.md) | [20/20](../agents/claude-code/traces/c10_e2e/c10t02_cli2/TRACE.md) |
| [c10t03_cli3](c10_e2e/c10t03_cli3/TASK.md) | CLI calculator #3 | [20/20](../agents/shs-code/traces/c10_e2e/c10t03_cli3/TRACE.md) | [20/20](../agents/claude-code/traces/c10_e2e/c10t03_cli3/TRACE.md) |
| [c10t04_cli4](c10_e2e/c10t04_cli4/TASK.md) | CLI calculator #4 | [20/20](../agents/shs-code/traces/c10_e2e/c10t04_cli4/TRACE.md) | [20/20](../agents/claude-code/traces/c10_e2e/c10t04_cli4/TRACE.md) |
| [c10t05_cli5](c10_e2e/c10t05_cli5/TASK.md) | CLI calculator #5 | [20/20](../agents/shs-code/traces/c10_e2e/c10t05_cli5/TRACE.md) | [20/20](../agents/claude-code/traces/c10_e2e/c10t05_cli5/TRACE.md) |
| [c10t06_cli6](c10_e2e/c10t06_cli6/TASK.md) | CLI calculator #6 | [20/20](../agents/shs-code/traces/c10_e2e/c10t06_cli6/TRACE.md) | [20/20](../agents/claude-code/traces/c10_e2e/c10t06_cli6/TRACE.md) |
| [c10t07_cli7](c10_e2e/c10t07_cli7/TASK.md) | CLI calculator #7 | [20/20](../agents/shs-code/traces/c10_e2e/c10t07_cli7/TRACE.md) | [20/20](../agents/claude-code/traces/c10_e2e/c10t07_cli7/TRACE.md) |
| [c10t08_cli8](c10_e2e/c10t08_cli8/TASK.md) | CLI calculator #8 | [20/20](../agents/shs-code/traces/c10_e2e/c10t08_cli8/TRACE.md) | [20/20](../agents/claude-code/traces/c10_e2e/c10t08_cli8/TRACE.md) |
| [c10t09_cli9](c10_e2e/c10t09_cli9/TASK.md) | CLI calculator #9 | [20/20](../agents/shs-code/traces/c10_e2e/c10t09_cli9/TRACE.md) | [20/20](../agents/claude-code/traces/c10_e2e/c10t09_cli9/TRACE.md) |
| [c10t10_cli10](c10_e2e/c10t10_cli10/TASK.md) | CLI calculator #10 | [20/20](../agents/shs-code/traces/c10_e2e/c10t10_cli10/TRACE.md) | [20/20](../agents/claude-code/traces/c10_e2e/c10t10_cli10/TRACE.md) |

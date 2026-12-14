{
  "data": [
    {
      "tag": "junit test_stack:test_pop_on_empty_stack_fails",
      "location": {
        "kind": "file",
        "file": "test_stack.py",
        "line": 3,
        "column": null
      },
      "name": "test_stack:test_pop_on_empty_stack_fails",
      "messages": [],
      "just_up": [],
      "just_down": [],
      "just_global": [],
      "refs": [
        "req Pkg.Pop",
        "req Pkg.Error Pkg.Stack@2"
      ],
      "framework": "pytest",
      "kind": "test",
      "status": "ok"
    },
    {
      "tag": "junit test_stack:test_failing",
      "location": {
        "kind": "file",
        "file": "test_stack.py",
        "line": 8,
        "column": null
      },
      "name": "test_stack:test_failing",
      "messages": [],
      "just_up": [],
      "just_down": [],
      "just_global": [],
      "refs": [
        "req Pkg.Fail"
      ],
      "framework": "pytest",
      "kind": "test",
      "status": "fail"
    },
    {
      "tag": "junit test_stack:test_errored",
      "location": {
        "kind": "file",
        "file": "test_stack.py",
        "line": 16,
        "column": null
      },
      "name": "test_stack:test_errored",
      "messages": [],
      "just_up": [],
      "just_down": [],
      "just_global": [],
      "framework": "pytest",
      "kind": "test",
      "status": "fail"
    },
    {
      "tag": "junit test_stack:test_skipped",
      "location": {
        "kind": "file",
        "file": "test_stack.py",
        "line": 19,
        "column": null
      },
      "name": "test_stack:test_skipped",
      "messages": [],
      "just_up": [],
      "just_down": [],
      "just_global": [],
      "framework": "pytest",
      "kind": "test",
      "status": "not run"
    },
    {
      "tag": "junit test_stack:test_value_is_positive[1]",
      "location": {
        "kind": "file",
        "file": "test_stack.py",
        "line": 23,
        "column": null
      },
      "name": "test_stack:test_value_is_positive[1]",
      "messages": [],
      "just_up": [],
      "just_down": [],
      "just_global": [],
      "refs": [
        "req Pkg.Value"
      ],
      "framework": "pytest",
      "kind": "test",
      "status": "ok"
    },
    {
      "tag": "junit test_stack:test_value_is_positive[2]",
      "location": {
        "kind": "file",
        "file": "test_stack.py",
        "line": 23,
        "column": null
      },
      "name": "test_stack:test_value_is_positive[2]",
      "messages": [],
      "just_up": [],
      "just_down": [],
      "just_global": [],
      "refs": [
        "req Pkg.Value"
      ],
      "framework": "pytest",
      "kind": "test",
      "status": "ok"
    },
    {
      "tag": "junit test_stack:test_recorded_property",
      "location": {
        "kind": "file",
        "file": "test_stack.py",
        "line": 28,
        "column": null
      },
      "name": "test_stack:test_recorded_property",
      "messages": [],
      "just_up": [],
      "just_down": [],
      "just_global": [],
      "refs": [
        "req Pkg.Warn"
      ],
      "framework": "pytest",
      "kind": "test",
      "text": ":Owner: a recorded owner",
      "status": "ok"
    },
    {
      "tag": "junit test_stack.TestPush:test_one",
      "location": {
        "kind": "file",
        "file": "test_stack.py",
        "line": 33,
        "column": null
      },
      "name": "test_stack.TestPush:test_one",
      "messages": [],
      "just_up": [],
      "just_down": [],
      "just_global": [],
      "refs": [
        "req Pkg.Push"
      ],
      "framework": "pytest",
      "kind": "test",
      "status": "ok"
    }
  ],
  "generator": "lobster_junit",
  "schema": "lobster-act-trace",
  "version": 3
}

# Coding Guideline

Since the introduction of the coding guideline,
we mostly follow the [_Black_ Code Style](https://black.readthedocs.io/en/stable/the_black_code_style/current_style.html).

Note that there is still older code around,
where the coding guideline has not yet been applied.


## Classes

The nomenclature of classes shall adhere to the following guideline:

- Classes shall use the `CamelCase` pattern.
- File names shall be equal to the class names, but all lower case letters.
- Private members shall have at least one leading underscore.
  Refer to [Private variables and name mangling](https://docs.python.org/3/tutorial/classes.html#private-variables)
  to read more about it.

Example:
```python
class CamelCase:
    pass
```
Here the file shall be named `camelcase.py`.

In general, files should not be too lengthy.
We don't want to give a specific limit on the number of lines.
Consider to keep classes in separate files,
instead of having one large file for multiple classes.


## Tests

### Requirements-Based Tests

Tests must assert against requirement-derived expected behavior.

Use a GIVEN-WHEN-THEN structure for system tests and unit tests to clearly specify the
initial context (GIVEN), the action being performed (WHEN), and the expected outcome (THEN).
Good examples can be found in the system tests of `lobster-ci-report`.

Within a test function, use this order:

1. function signature
2. test docstring
3. `# lobster-trace:` comments

Example:

```py
def test_meta_tag(self):
    """Test to check the presence of meta tag in the HTML report."""
    # lobster-trace: html_req.Meta_Tag_In_Html_Report
```

### Framework

We are using the `unittest` test framework for unit and system tests.
Test class names shall consist of the name of the class under test, 
with a `Test` postfix.

Example:
```python
from unittest import TestCase

class CamelCaseTest(TestCase):
    def test_function1(self):
        instance_under_test = CamelCase()
        result = instance_under_test.function1()
        self.assertEqual(True, result)
```

The file name shall be `test_camelcase.py`

## Pylint
Following Pylint is mandatory and enforced through CI checks.
For legacy reasons, its configuration is given in several files:

| File | Scope |
| --- | --- |
| [pylint3.cfg](pylint3.cfg) | production code |
| [tests_system/pylint3.cfg](tests_system/pylint3.cfg) | system tests |
| [tests_unit/pylint3.cfg](tests_unit/pylint3.cfg) | unit tests |

## Architecture
Consider to create classes with dedicated properties over using dictionaries with keys.

Example of the preferred approach:
```python
from dataclasses import dataclass


@dataclass
class Car:
    color: str

car = Car(color="red")
```

Counter-example of the disfavoured approach:
```python
car = {"color": "red"}
```
The latter examples with a dictionary is easier to get started with,
but it is harder to maintain and refactor.
Also pylint will not be able to give warnings when accessing a key that does not exist.


## Comments

It's good to avoid inline comments and single line comments should be preferred.

```python
def generate_lobster_report():
  
  # Please prefer to use this single line commenting style for better readability.
  lobster_report = ""
  
  return lobster_report  # Avoid commenting style like this comment.
```


## Documentation Strings a.k.a. Docstring

### One line docstring

One line docstrings as the name suggests, should fit in one line

Example:
```python
def sum_of_two_numbers(number1, number2):
  """Return the sum of two numbers."""
  return number1 + number2
```


### Multi-line docstring

Multi-line docstring consists of a single line summary with a blank line followed by it and then followed by more
detailed description. To know more about it please visit official documentation [Python Multi-line docstrings](https://peps.python.org/pep-0257/#multi-line-docstrings).

```python
def generate_lobster_report(data, metadata):
  """
  Function to generate a lobster report.

  Keyword arguments:
  data -- data contains the actual data used to generate the report
  metadata -- metadata about the report
  """
  
  # some operations
  lobster_report = ""
  return lobster_report
```


## Blank lines

- Top-level functions and classes should be separated by 2 blank lines.
- A single blank line should be added between two methods of a class.
- Used blank lines inside a function/method based on logical sections and refrain from adding too much blank lines.


## Imports

Imports should always be added on top of the file and there order should be as in the below mentioned sequence.
- Standard library imports
- Third-party imports
- Application imports

Add a blank line between each type of imports.


- ### **Direct package/Module imports**
  - ```python
    # This is Correct
    import sys
    import os
    
    # Don't do this
    import sys, os
    
    # This one is fine
    from os import path
    ```
- ### **Absolute vs relative imports**
  - As per the PEP 8 guidelines absolute imports are recommended over relative imports.
  - ```python
    import lobster.items
    from lobster import items
    from lobster.items import Implementation, TracingTag
    
    # Although in case of complex package layouts relative imports are acceptable
    
    from .items import Implementation
    ```

- ### **Long import statements**
  For long import statements i.e. line length more than 88 characters, use the below format for import statements
  ```python
  from lobster.items import Tracing_Tag, Requirement, Implementation, Activity, Tracing_Status
  # The above import line is above 88 characters so surround the import statements using 
  # round brackets.
  
  from lobster.items import (
  Tracing_Tag, Requirement, Implementation, Activity, Tracing_Status
  )
  ```

- ### Important points
  - #### **Use relative imports only when the package structure is complex like one given in the example below**
  - #### **Do not use wildcard imports as it makes unclear exactly what is used from the imported package/module**
    - Example of wildcard imports
    ```python
    # Don't use wildcard imports
    from lobster import *
    ```


## String Quotes

Python supports single quoted as well as double-quoted strings. The PEP8 guideline doesn't have any guideline to use these.
But using one style would help the reader on focusing on the code and avoid any distraction.
The *Black coding style recommends to used double-quoted string as it match with the 
docstring standard as per PEP8*


## Function Lengths

There is no standard as such defined for the length of the functions.
However, if a functions is too long i.e lot of screen scrolling required to read as a whole then it is advisable to identify 
and club related code and move them to new functions. Breaking the code into smaller functions would also help in code reusability.


## Constants

Define constants at the module level.
Use the `SCREAMING_SNAKE_CASE` convention.

Example : `SCHEMA`, `ERROR_SEVERITY`


## Exception boundary and user-facing reporting

- Lower-level validation and construction helpers shall raise exceptions for semantic or input
  errors instead of calling the message handler directly. This keeps the logic pure and makes it
  easy to test without coupling the algorithm to CLI/reporting concerns.
- Error presentation shall happen at the caller that owns user-facing reporting. In practice, that
  means the outer layer (for example, the report/config entry point or CLI wrapper) catches
  `LOBSTER_Error`/`LOBSTER_Exception` and converts it to `mh.error(...)`, printed output, or an
  exit code.
- Public API functions shall always raise exceptions and never report errors with `print`.
- The code base is not fully consistent today; some older code mixes validation and reporting in the
  same function. Any new implementation shall follow the exception-boundary pattern above: raise in
  the callee, handle in the caller. This avoids inconsistent return paths and keeps linting and
  error handling predictable.


## Branch naming

Branch names shall consist of a type prefix, a slash, and a short descriptive name:
`<type>/<name>`.

| Prefix | Use when the branch contains |
| --- | --- |
| `feature/<name>` | changes or code related to a new feature |
| `fix/<name>` | a bug fix |
| `internal/<name>` | changes that are not relevant to the user and concern the internal technical part only |

Examples:
- `feature/json-output-option`
- `fix/missing-tag-in-report`
- `fix/cpp-missing-tag`
- `internal/refactor-config-parsing`

Use lower case letters and separate words in `<name>` with hyphens.

### Tool scope

If a branch affects a single tool under `lobster/tools/<tool>/`,
the name may start with the tool name, for example `fix/cpp-missing-tag`.
This is optional.

### Relation to the changelog

The prefix indicates whether the change is visible to users:

- `feature/` and `fix/` branches are user-visible and shall normally include
  an entry in [CHANGELOG.md](CHANGELOG.md).
- `internal/` branches are not user-visible and normally need no entry in
  [CHANGELOG.md](CHANGELOG.md).


## Copyright

Refer to [CODING_GUIDELINE_COPYRIGHT.md](CODING_GUIDELINE_COPYRIGHT.md) for copyright header requirements and examples.

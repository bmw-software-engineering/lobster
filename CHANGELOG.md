# LOBSTER Release Notes

## Changelog

### 1.1.3-dev

* `lobster-pkg`: Test packages without a lobster-trace are now listed with
  their path instead of only the file name, as packages with a trace already
  are. Previously, packages with the same name in different folders replaced
  each other in the output. The tags and locations of packages without a
  lobster-trace in sub-folders change as a result.

* All LOBSTER tools that read user input files now accept files which start 
  with a UTF-8 byte order mark (BOM).

### 1.1.2

* `trlc bazel dep`: update to trlc==4.0.0

* `lobster-html-report`:
  - Render the tracing policy diagram without Graphviz or other external tools,
    using uniform white nodes with a shared coloured accent stripe.
  - Remove the `--dot` option and `dot_path` API parameter.
  - Clearly mark the tracing policy visualization as not qualified for safety-related use.

* `lobster-junit`: New tool, released in the new package
  `bmw-lobster-tool-junit`. It extracts tracing tags from JUnit XML test
  reports of any test framework, for example pytest, and from GoogleTest
  reports, detecting the dialect of every report. For GoogleTest reports it
  writes the same items as `lobster-gtest`. The reports are read in sorted
  order, and an XML file which is not well-formed is reported with its filename
  and fails the tool.

* Bazel: New rules `test_report` and `lobster_junit`, and subrules
  `subrule_test_report` and `subrule_lobster_junit`. `test_report` runs a test
  of any framework with its runfiles and passes the location of its XML report
  in the environment (`XML_OUTPUT_FILE`, `GTEST_OUTPUT`) instead of as command
  line arguments, so that e.g. `py_test` targets can be traced. It fails for a
  test which inherits environment variables (`env_inherit`). The existing
  rules `gtest_report` and `lobster_gtest` are unchanged, except that the
  action of `lobster_gtest` has the mnemonic `LobsterGtest`.

* `lobster-gtest`:
  - XML files in which no test case has a `status` attribute, e.g. JUnit XML
    reports of pytest, are now ignored instead of aborting the tool with a
    `KeyError`. The output for GoogleTest reports is unchanged.
  - The XML report which Bazel generates for a test that crashed or did not
    write a report (it contains the Bazel test log) is now ignored. Previously
    its test case was reported with the status `ok`, although the test had
    failed.
  - A skipped test (`result="skipped"` or a `skipped` element) now has the
    status `not run` instead of `ok`, and a test with an `error` element now has
    the status `fail` instead of `ok`.
  - The XML files are read in sorted order, and an XML file which is not
    well-formed is reported with its filename and fails the tool.

### 1.1.1

* Documentation:
  - Fixed typos in the `lobster-tool-cpp` and `lobster-tool-python` package READMEs.
  - Introduced a LOBSTER logo.

### 1.1.0

* Created the initial LOBSTER Safety Manual as a baseline safety guidance document.
  It will be updated and refined as needed.

* `Python support`: Drop support for Python versions below 3.10.

* Reworked the requirements and the way use cases are traced.
  This could impact your tool qualification strategy for ISO 26262.
  Please check carefully.

* `lobster-trlc`:
  - Added support for experimental feature TRLC Markdown which takes
  `.trlc.md` as a valid input file extension.

* `trlc bazel dep`: update to trlc==3.1.2

* `lobster-report`:
  - Tracing policies can now be written in `yaml` files or in the custom LOBSTER file
    format.
    A deprecation warning will be shown on `stdout` if the user provides a configuration
    file in the custom LOBSTER file format.
    Support for this format will be removed in a future release.
    All users are encouraged to switch to the `yaml` file format.
  - Lifted the restriction that levels in the tracing policy must be defined in order.
    Example:

    ```
    implementation "Tests" {
      source: "tests.lobster";
      trace to: "Requirements";
    }

    requirements "Requirements" {
      source: "requirements.lobster";
    }
    ```

    Here `Tests` traces to `Requirements`, which is only declared afterwards. This
    used to be rejected with `unknown item Requirements`; it is now accepted.

* `lobster-ci-report`:
  - Added `--show-coverage` command line flag which additionally prints the per-level
    coverage summary after the
    list of problematic items. Default behavior without the flag is unchanged.
  - Bazel integration supported:
    A relative report file path is now resolved against the `BUILD_WORKING_DIRECTORY`
    environment variable, if set (this variable is set by `bazel run`), so that a path
    typed relative to the repository root works as expected even though `bazel run`
    executes the tool from a different working directory. If the variable is not set,
    the path is resolved relative to the current working directory as before.
  - Improved help message when using the `--help` command line argument.

* `lobster-codebeamer`:
  - Added the API-only `item_to_text` parameter to the configuration object of the
    `lobster_codebeamer` API for populating the LOBSTER item's text property.
    For example, the API user may provide a function that returns a `String` for the
    LOBSTER item based on the Codebeamer item's data.
  - Fixed a Windows crash caused by specifying a directory, rather than a file, for
    the `--config` argument.

* `lobster-online-report`:
  - Fixed a problem where `lobster-online-report` kept the Git repository folder
    locked after it had finished, because the Git helper processes of the repository
    were not released. On Windows this prevented deleting or moving the folder
    (`PermissionError: [WinError 32]`).

* `lobster-html-report`:
  - Implementation items now display their text blocks in the report.

* Removed wrong statement from `schemas.md` regarding "status" field.

### 1.0.6

* Call Lobster Report via bazel directly instead of using a symlink

### 1.0.5

* Added stable Python APIs and API documentation pages for the tools `lobster-python` and `lobster-trlc`.


### 1.0.4

* `lobster-gtest`:
  - Export all record properties for report generation: Enable GWT Pattern
  - Minimize Bazel Gtest output to `stdout` during bazel build

* `lobster-codebeamer`:
  - Added `baseline_id` support for cbQL queries. When set, the tool queries
    items at the specified Codebeamer baseline revision.
  - `baseline_id` combined with `import_tagged` or a numeric `import_query`
    now raises an error instead of being silently ignored (ISO 26262 TCL3
    qualification support).

* `trlc bazel dep`: update to trlc==3.0.0

* `lobster-rst-report`:
  - New tool: Generate reStructuredText traceability reports for inclusion
    in Sphinx documentation projects.
  - Supports single-page (`--out`) and multi-page (`--out-dir`) output modes.
  - Requires the `sphinx-design` Sphinx extension for dropdown and grid
    rendering, and `sphinx.ext.graphviz` for the tracing policy diagram.
  - Includes coverage summary table, tracing policy diagram (Graphviz),
    issues list, and detailed item cards with cross-references.
  - Codebeamer items are rendered as clickable hyperlinks.
  - Bazel integration via `subrule_lobster_rst_report` (opt-in).

* Refactored `is_dot_available()` into `lobster.common.graphviz_utils`
  (shared between `lobster-html-report` and `lobster-rst-report`).

* Fixed wrong links in [README](README.md).

### 1.0.3

* `lobster-html-report`:
  - [Bazel]: Added a parameter to specify the source root of the html report.
    Make sure that links to source files work correctly.

* `lobster-pkg`:
  - Introduced API function.
    Added API function for the tool `lobster-pkg` which takes `PkgToolConfig` as input
    and extracts tracing values from package files.
    This is similar to running the tool `lobster-pkg`.

* `lobster-trlc`:
  - Updated documentation to explain how to use the version flag (`version-field`) parameter
    in conversion rules and how it affects generated versioned tags.

* `lobster-report`:
  - Fixed edge-case exception when loading a `*.lobster` file raised an `AssertionError`.
    The error was not propagated to the error output stream, but another exception was
    created instead.

* `lobster-json`:
  - Fixed crash when processing empty JSON files. The tool now exits gracefully with
    return code 1 and prints a proper error message to stderr: "Input file contains invalid JSON."

* Fixed python infrastructure to support more python versions than 3.9

* All tools now automatically create output directories if they don't exist.
  Previously, tools would crash with an exception if the specified output
  directory path did not exist. This enhancement improves usability and
  prevents unexpected failures when working with nested directory structures.

* `lobster-codebeamer`:
  - Improved error messages with detailed troubleshooting information:
    - Connection timeout errors now include the URL and suggest increasing timeout parameter
    - Connection errors provide actionable steps like checking internet connection and increasing retries
    - Network errors include clear failure reasons and suggested actions
    - HTTP response errors now include status code and reason
  - Changed default value of `verify_ssl` to `True`
  - If the configuration file contains an invalid schema value, an exception is raised.
    Earlier the fallback "activity" was used.

* API documentation
  - Created comprehensive API documentation using Sphinx for better user experience across all LOBSTER tools.
  - Added detailed examples and configuration parameters for `lobster-codebeamer`,
  `lobster-cpptest`, `lobster-report`, `lobster-html-report`, and `lobster-online-report` tools.

* Included Python 3.13 in the CI test matrix.

### 1.0.2

* `lobster-trlc`:
  - Added system tests for `lobster-trlc` tool qualification.

### 1.0.1

Fixed Bazel execution of system tests.

### 1.0.0

This release has got many system tests, which may help to
qualify tools according to use cases in the context of
ISO 26262.
Please refer to [QUALIFICATION.md](QUALIFICATION.md) for more details.

Changes:

* `lobster-cpp`:
  - Removed feature to write output to `stdout`.
    This decision has been made to align the behavior of `lobster-cpp` with all other
    LOBSTER tools, and to reduce the complexity of the tool.
    This simplifies testing and tool qualification in the future.

    The output file must be specified through the `--out` command line argument.
    Its default value is `cpp.lobster`.

* Standardized tool API naming convention:
  - `cb_query_to_lobster_file` → `lobster_codebeamer`
  - `generate_report_file` → `lobster_report`
  - `cpptest_items_to_lobster_file` → `lobster_cpptest`

* `lobster-html-report`:
  Unused `id` attribute from `h5` tag in the HTML report was removed.
* `lobster-online-report`:
  Fixed tool name in help message.
* `lobster-report`:
  Fixed tool name in help message.
* `lobster-ci-report`:
  Fixed tool name in help message.

### 0.14.5

* Bazel fixes:
  Fixed error message of missing folder `assets` when running `lobster-html-report`
  as a Bazel target.

* `lobster-html-report`:
  New `<div>` elements are introduced for the sub-sections inside of detailed report section.

### 0.14.4

* Bazel fixes:
  - removed unnecessary dependency to `setuptools`
  - added test targets for all system tests

* `lobster-html-report`:
  - Improved error handling: if the tool has an internal error it no longer creates an
    empty output file (except in very rare scenarios where the OS succeeds to open the
    file but fails to write content to it, e.g. if disk space is exhausted).
  - Added API function `lobster_html_report` which is similar to calling the tool.

* Increased the TRLC version to 2.0.2 when running `lobster-trlc` with Bazel.

* `lobster-online-report`:
  - Improved support for git submodules.
  - Now requires a config file as a command line argument.

### 0.14.3

* Fixed Bazel configuration.
* Add LOBSTER version to the HTML output file of `lobster-html-report`.

### 0.14.2

Add Bazel targets

* to run system tests and most of the unit tests using `bazel test //...`
* to run the LOBSTER tools, e.g. `bazel run //:lobster-codebeamer -- --version`

### 0.14.1

* Add feature to read command line arguments from a file for the following tools:

  - `lobster-trlc`
  - `lobster-codebeamer`
  - `lobster-cpp`
  - `lobster-gtest`
  - `lobster-pkg`
  - `lobster-python`
  - `lobster-ci-report`
  - `lobster-online-report`
  - `lobster-online-report-nogit`
  - `lobster-html-report`
  - `lobster-report`

  This feature allows to specify a path to a file which contains command line arguments.
  The path must be prefixed with the `@` character so that the above mentioned tools
  understand that the argument is a path to an argument file (and not an argument on its
  own).

  Example:


  ```sh
  > lobster-report --version
  ```

  could be replaced by

  ```sh
  > lobster-cpptest @arguments.txt
  ```

  where the content of `arguments.txt` is as follows:

  ```txt
  --version
  ```

* `lobster-trlc`:
  - Add command line argument `DIR|FILE` which allows to specify input files.
    This argument works in combination with the configuration file parameters `inputs`
    and `inputs-from-file`.

### 0.14.0

* Introduced API function:
  - `generate_report_file`:
    This is API function for the tool `lobster-report` which takes lobster config file as input
    and generates the lobster report.
    This is similar to running the tool `lobster-report`.

* `lobster-report`
  - Removed user error messages in case the `custom_data` section contains invalid data.
    Python will nevertheless exit with return code 1, as previously.
    The section is not intended to be modified by users.
    Removing the error messages helps to increase the branch coverage.

* `lobster-cpptest`:
  - All custom markers have been removed. The tool now supports only the `req` marker. This marker is handled through hard-coded logic.
  - The tool now accepts exactly four configuration attributes in config file: `output_file`, `codebeamer_url`, `kind` and `files`.
  - Note: The tool now generates only one output file per execution.

* `lobster-trlc`:
  - The tool no longer searches for `*.rsl` and `*.trlc` files in  the current working
    directory if `inputs` and `inputs-from-file` are both empty.
    This change has been introduced as a safeguard to increase the probability that
    users will detect errors in their configurations.
  - Introduced YAML schema validator to verify the configuration file format.
    This implies a stricter validation of the configuration YAML file than previously.
  - Removed the necessity for a separate configuration file where the user had to define
    the rules how to convert a TRLC record object into a LOBSTER item, like this:

    ```
    package.typename {
      description = field_name
      tags "test" = field_name
    }
    ```

    The tool now uses a single YAML configuration file instead.

    These conversion rules must now be specified in pure YAML syntax.
    The configuration parameter is called `conversion-rules`
    For more details please see
    [packages/lobster-tool-trlc/README.md](packages/lobster-tool-trlc/README.md).

* `bmw-lobster-tool-trlc` Python Package:
  - Fix wrong dependency information in packaging instructions for wheel file (`setup.py`).
    Only the package [bmw-lobster-tool-trlc](https://pypi.org/project/bmw-lobster-tool-trlc/)
    was affected, not the package
    [bmw-lobster-monolithic](https://pypi.org/project/bmw-lobster-monolithic/), which also
    includes the tool `lobster-trlc`.
    The minimum required version of [TRLC](https://pypi.org/project/trlc/) is v2.0.1, not v1.2.2.
    ```
    > pip install bmw-lobster-tool-trlc
    ```
    will now correctly require `trlc>=2.0.1`.

* Introduce `lobster-pkg` tool:
  Tool to extract lobster traces from `*.pkg` and `*.ta` files.

### 0.13.2

* `lobster-html-report`
  - The timestamp for git SHA now appends `UTC` to make it clear about the timeszone.

* `lobster-codebeamer`
  - The retry logic uses exponential backoff feature instead of retrying successively
    without any time gap. The exponential backoff factor is set to 1 so the
    interval of calls will be 1s, 2s, 4s, 8s and so on.

* `lobster-cpp`:
  - Supporting comma-separated lists of tags in one line.
    The code snippet below shows that there are two tags, `namespace.requirement_id1` and
    `namespace.requirement_id2` in the same line.
  - If `clang-tidy` reports an error which is not part of the exclusion list given through
    `--skip-clang-errors`, then `lobster-cpp` repeats this error and prints it to standard out.
  - Include more characters like `<` and `>` as valid C++ function name characters,
    which are needed e.g. for C++ templating and operator overloading.
    That is, now an operator overload can be traced against a requirement.
    Here is an example:

    ```cpp
    std::ostream& operator<<(std::ostream& os, const Fruit<double>& fruit) {
      // lobster-trace: namespace.requirement_id1, namespace.requirement_id2
      os << "Hi there!";
      return os;
    }
    ```

    With an earlier version this would result in a message like this:

    ```
    could not parse line
    file.cpp:10:15: warning: function operator<< traces to namespace.requirement_id [lobster-tracing]
    ```

* `lobster-cpptest`:
  - Remove undocumented feature to print the output to `stdout` instead to a file.
    If the user specified an empty string `""` as `output` value in the configuration
    file, then previously the output was written to `stdout`.
    Now the tool assumes that a valid file name is provided, and raises an error if that
    file cannot be opened for writing.
    The feature has been removed to simplify the tool qualification in the sense of ISO 26262.
    If a feature is not available, then it does not need to be qualified.

### 0.13.1

* Introduced API functions:
  - `apply_github_urls`:
    Instead of running the tool `lobster-online-report-nogit` users
    can write their own Python scripts and import the function
    to achieve the same result as when running the tool.
  - `cb_query_to_lobster_file`:
    This function downloads items from codebeamer and serializes them in the
    LOBSTER interchange format to a file.
    This is similar to running the tool `lobster-codebeamer`.

* `lobster-report`:
  - Removed the features to use the `with kind` and `with prefix` filter expressions
    and the `with valid_status` validation condition in the tracing policy.
    It is no longer possible to use those.
    The LOBSTER development team has made the design decision that filtering or
    validating the input items is not the duty of LOBSTER.
    The LOBSTER tools shall follow the philosophy to "do one thing only".
    If a user wants to filter out certain items, or make sure that the input is in a
    certain quality state, then the user has to take care to prepare the input data
    to LOBSTER accordingly.
    The reason behind this decision is to focus more on tool stability and tool
    qualification in the sense of ISO 26262.
    A tool with less features and less lines of code is easier to qualify.
    If really necessary, it takes only little effort to write a script and use the
    LOBSTER api to read `*.lobster` files (generated by e.g. `lobster-trlc`), filter it,
    and save it back.

* `lobster-cpptest`
  - Improve the requirement detection regex. The sub-comment-blocks starting
    with `@requirement` and ending with `@` would be considered.

* `lobster-cpp`:
  - Fixed handling of `--skip-clang-errors` where a closing bracket `]`
    needed to be appended to the error names.
    Previously the command line option had to be specified like this:
    ```
    --skip-clang-errors=clang-diagnostic-error]
    ```
    With this fix the bracket is not needed, as one would expect:
    ```
    --skip-clang-errors=clang-diagnostic-error
    ```
    See also [issue 276](https://github.com/bmw-software-engineering/lobster/issues/276).

* `lobster-codebeamer`:
  - Improved error message in case the specified path to the configuration file
    is a directory and not a path.
  - Added error message if neither `import_query` nor `import_tagged` is specified
    in the configuration file.
  - Add warning message if the file given through the configuration parameter
    `import_tagged` contains references which cannot be converted to integer
    in base 10. Codebeamer IDs are always integer values, so such a reference
    cannot represent a Codebamer item.

* `lobster-online-report`:
  - Fixed escaping of characters in paths.
    If a path contained whitespace or other characters that are not
    allowed in a URL, these are now properly converted.
    For example, whitespace becomes `%20`, or `ß` becomes `%C3%9F`.
  - Fixed issue on MacOS: The computation of the relative path between a file
    and the repository root failed unless all paths were given in a normalized
    form.
    Now paths are resolved before computing the relative path.

* `lobster-online-report-nogit`:
  - Fixed escaping of characters in paths.
    If a path contained whitespace or other characters that are not
    allowed in a URL, these are now properly converted.
    For example, whitespace becomes `%20`, or `ß` becomes `%C3%9F`.
  - Improved the error message in case a file is not found.
    The tool exits with return code 1 instead of crashing with an exception.

* `lobster-html-report`:
  - Fixed rendering of HTML in case the input data contained HTML code.
    If a LOBSTER item in the input file contained for example the text `<s>`
    in its name, then that was injected into the generated HTML.
    This caused an HTML injection issue.

### 0.13.0

* `lobster-online-report-nogit`

  This new tool is similar to `lobster-online-report`, but does not
  call the `git` tool to obtain information about the repository.
  Instead it relies solely on information provided by the user through
  command line arguments.

* `lobster-report`
  - If there are zero items in one level of the tracing policy, then this level now
    shows a coverage of 0%.
    Previously its coverage was 100%.
    Note that the coverage ratio cannot be computed in a mathematical way if there
    are zero items, because the formula requires to divide by the total number of items.
    If this denominator is zero, obviously the division cannot be performed.
    So neither 100% nor 0% makes sense, but choosing 0% is the safe decision
    when the tool is used in a safety-critical context.
    Having zero input items is probably not what the user intended to do,
    and shall be notified about this empty input.
    The user has a greater chance to detect this empty input if the report shows 0% coverage
    compared to 100%, which indicates that everything is okay.

* `lobster-cpp`
  - The file basename is used to construct the function UID.
    A counter is then appended to the basename to handle situations where files in
    different folders have the same basename.
    Now `lobster-cpp` and `lobster-cpptest` use the same logic to generate function UIDs.
  - The `*.lobster` output file uses the absolute path for location entries instead of a
    relative path.
    This simplifies the usage of the LOBSTER tools, for instance in a CI system, where
    different tools are called from different working directories.

* `lobster-codebeamer`
  - Fix for handling `references` as a list of field names instead of a dictionary.

* `lobster-html-report`
  - The SVG's in the HTML report were rendered on every use. Now the SVGs
    are rendered once and reused for at all the remaining occurences.
    This will reduce the overall HTML file size.
  - Displays custom data (if provided) in the top-right corner of the HTML report.
  - Added Markdown rendering support for the description field in the HTML report.
    Added a new command line flag `--render-md` to enable this feature.

* `Separate Coverage Reports`
  - Separate coverage reports for unit tests (`.coverage.unit`) and system tests (`.coverage.system`).

### 0.12.2

* `lobster-online-report`
  - Fix for git hash generation for submodules when the tool is executed from
    outside a git repository where the submodule is specified as a relative path.

* `lobster-cpptest`
  - Add support for identical test case files in different folders:
    If test cases exist in different files with the same file names, same test case names
    and same line numbers, then previously these were treated as duplicate definitions
    by `lobster-report`.
    Now `lobster-cpptest` generates a unique ID by appending a counter to the file base
    name, which is used as tag in the final report.
    An alternative had been to use the absolute or relative path of the file instead of
    just the file base name, but that would have decreased the readability of the report.

* `lobster-html-report`
  - Fix bug where `/cb` appeared twice in codebeamer URLs, leading to an incorrect URL.
  - Fix bug where codebeamer URLs always pointed to the HEAD version of the codebeamer item,
    even if a specific version was given.
  - Add encoding tag to HTML header.
    This fixes rendering issues of symbols in the generated HTML file.

### 0.12.1

* `lobster-html-report`
  - Fix for timestamp generation of git hashes for git submodules.

* `lobster-codebeamer`
  - Added configurable retry logic for HTTPS requests. Introduced support for two new YAML configuration parameters:
    - `retry_error_codes`: A list of HTTP status codes (e.g., `[429, 503, 504]`) that should trigger a retry.
    - `num_request_retry`: An integer specifying the maximum number of retry attempts if a request fails with a status code from `retry_error_codes`.
  - Fix for `.netrc`-based authentication handling in the `lobster-codebeamer` tool when
  fetching the machine name (domain name).

* `lobster-cpptest`
  - The tool now writes orphan tests into all output files.
  - It now displays a test-name instead of a fixture-name
  in the lobster-report and lobster-html-report.

* `lobster-online-report`
  - Fix for git hash generation when the tool is executed from
  outside a git repository where the .git folder is not available.
  - Reformulate the summary message so that it becomes clear whether the input file has been modified, or whether a new output file has been created.

* `lobster-cpp`
  - The uses the relative file path of a c++ file to generate
  the unique identifier of a function in that file. This way files with identical
  names (but in different folders) are supported, and they can even have
  C++ functions with identical names without running into a
  "duplicate definition" problem.
  Previously only the file's base name was used.
  - Add command line argument `--skip-clang-errors` to `lobster-cpp`.
  This argument allows the user to specify a list of `clang-tidy`
  errors which shall be skipped.

### 0.12.0

* `lobster-trlc` and `lobster-json`
  - All command-line arguments except  `--config` and `--out` are
  moved to Yaml based config file. `--config` and `--out` command-line arguments are still supported.

* `lobster-python`
  - Add a note to [lobster-python](packages/lobster-tool-python/README.md)
  that it can be used for [Bazel](https://bazel.build/) files, too.
  - When running `lobster-python --activity` the tool assumes that Python methods with the following name pattern are tests:
    - name starting with `_test` or `test`
    - or name ending with `test`

    Previously only `test` was considered.

* `General updates`
  - Update installation instructions with `pip3` and `pipx`.

### 0.11.0

* `lobster-codebeamer`
  - Change the behavior of `lobster-codebeamer` such that an output file is always created, even if the codebeamer server has returned zero items.
  - The tool used to append `/cb` to the `root` parameter in config file
  and now the user explicitly needs to add it while specifying the `root`.

* `lobster-trlc`
  - now requires at least version 2.0.1 of TRLC,
  as TRLC 2.0.1 contains the important bug fix
  [Detecting duplicated components](https://github.com/bmw-software-engineering/trlc/pull/121),
  including an essential improvement in the
  [Language Reference Manual](https://bmw-software-engineering.github.io/trlc/lrm.html).

    Without the TRLC bug fix `lobster-trlc` will not detect all traces if TRLC authors exploit the bug.

    Imagine the following TRLC snippet:
    ```
    Requirement Windscreen_Wiper {
      derived_from = [Safety_Critical_Requirement]
      derived_from = [Boring_Requirement]
    }
    ```
    Here the trace from `Windscreen_Wiper` to `Safety_Critical_Requirement` will not
    be detected by `lobster-trlc` if the version of `trlc` is less than 2.0.1.

* `lobster-online-report`
  - The `--commit` command line argument in the tool is now
  removed and no longer available. It was redundant and is already replaced by the
  automated git hash feature that doesn't require user intervention and is handled
  by the code. See changelog `0.10.0` for more information.

* `lobster-cpptest`
  - Removed limitation from `lobster-cpptest` which skipped output files that had less than two LOBSTER items.

* `lobster-json`
  - Minor fix of handling multithreading.
  - Introduced YAML-based configuration for `lobster-json`, replacing individual command-line arguments.
  - Added a `--config` argument to specify a YAML configuration file.
    - Eliminated the command-line arguments `--single`, `--inputs`, and `--inputs-from-file`,
    unifying user interaction across all lobster tools. Values can now be specified
    using the YAML configuration file.
    - The argument `--out` is still supported as command line argument, and takes precedence over any value given in the YAML configuration file.

* `lobster-html-report`
  - The title and placeholder for search box is renamed to `Filter` in
  tool.
  - The tool gives consistent error message if the input file does not exist, even if the user specified no value. In that case the tool tries to open the file called `lobster.report` in the current working directory as input, and it gives the same error message if that file does not exist.

* `lobster-report`
  - If the constraint `valid_status` is omitted in the configuration file, then no status check is performed.

* `General updates`
  - Include dependency to `PyYAML` in [requirements.txt](requirements.txt).

### 0.10.0

* `lobster-html-report` adds actual git commit hashes to the source in the HTML report.

* `lobster-online-report` now contains the actual git commit hashes when the user executes the tool.

* The configuration management for the following tools has been migrated from
  command-line arguments to YAML configuration files.
  * `lobster-cpptest`
  * `lobster-codebeamer`

### 0.9.21

* `lobster-codebeamer` now supports query string along with query ID, query string (cbQL) can be passed
  as a command line argument to `--import-query` for the tool `lobster-codebeamer`.

* `lobster-html-report` has the following updates.
  * Filter items by status (Ok, Missing, Partial, Warning, Justified)
  * Hide/Unhide Issues.
  * Search in issues and detailed report.

* Add support to view version for lobster tools for following tools:
  - `lobster-ci-report`
  - `lobster-codebeamer`
  - `lobster-cpp`
  - `lobster-cpptest`
  - `lobster-gtest`
  - `lobster-html-report`
  - `lobster-json`
  - `lobster-online-report`
  - `lobster-python`
  - `lobster-report`
  - `lobster-trlc`

### 0.9.20

* Add `--compile-commands` flag to `lobster-cpp`. This allows to specify a path to the
  compile command database and is effectively a wrapper around the `-p` argument of
  `clang tidy`. See the official documentation of `clang tidy` for more details on this
  parameter.

* `lobster-cpptest` writes absolute paths into its `*.lobster` output files instead of
  paths relative to the current working directory.

* If a `*.lobster` file contains a tag more than once, then an error message
  ("duplicated definition") is printed for each consecutive entry with the same tag,
  instead of printing it just for the first entry.
  The following tools are affected:
  * `lobster-codebeamer`
  * `lobster-report`

* Enhanced Configuration Management: Transitioned from command-line arguments to YAML
  configuration files for LOBSTER-Codebeamer tools.

  **Rationale:** Managing numerous parameters via command-line arguments was cumbersome and error-prone for users.

  **Benefits:** Improved configurability, better readability, and simplified management of tool settings.

* `lobster-gtest` accepts XML nodes other than `testcase`, but ignores them.

### 0.9.19

* `lobster-trlc` requires TRLC version 2.0.0.

* Fixed bug in `lobster-python` where the tag for functions was constructed by using
  only the class name, not the function name. Now both the class name and function name
  are included in the tag.

* Add support to `lobster-codebeamer` to generate output using the following schemas:
  - requirement
  - implementation
  - activity

  The user can select the schema with a command line flag,
  or through the configuration file.

* Fixes packaging of `bmw-lobster`.

### 0.9.18

* Added a new tool `lobster-cpptest` which can extract references
  from C++ unit tests using various regex patterns.
  The references must be provided in a format similar to Doxygen comments.

* The `lobster-codebeamer` tool now uses an authentication token.
  Token can be added either in the config file or as an argument.

* The `lobster-python` tool adds the counter logic to the function
  identifier. This improves the situations where different functions have
  the same name. Line numbers are no longer used in the identifier.

* The `lobster-codebeamer` tool now supports `refs` as an upstream reference

* The `lobster-online-report` tool now works with config files located in
  main- and submodules of a repository. This feature needs `git 1.7.8` or higher.

* The `lobster-codebeamer` tool now allows items without summary

* The `lobster-codebeamer` tool now uses codebeamer api v3.
  Please note that the api v3 returns the value "Unset" for a codebeamer
  item status if the status is actually empty. The api v1 did not return
  any value at all for an item with a missing status. This means that the
  resulting lobster file will now contain "Unset" as status information,
  too, instead of `Null`.

* The `lobster-html-report` tool now supports argument `--high-contrast` to use
  a color palette with a higher contrast for easier visualization.

### 0.9.17

* The `lobster-python` tool now adds the line number to the function
  identifier. This supports situations where different functions have
  the same name

* The `lobster-json` tool now adds the filename to the test identifier.
  This allows to have multiple json elements with the same name in
  different source files

* The `lobster-html-report` tool now supports argument `--dot` to specify
  the path to the graphviz dot utility instead of expecting it in PATH

* The `lobster-online-report` tool now supports argument `--out` to specify
  the output file instead of editing the input report

* Adds `with kind` and `with prefix` functionality in lobster.conf files

### 0.9.16

* Fix infinite loop in `lobster-json` on Windows when given absolute
  paths.

* The `lobster-python` tool now also supports decorators with `.` in
  their name.

* The `lobster-python` tool now adds any tags on the test class to all
  tests in that class (in `--activity` mode only).

* The `lobster-python` tool now supports lists of tags in decorators.

### 0.9.15

* The `lobster-html-report` tool now respects line-breaks in item
  descriptions.

* The `lobster-python` tool now also includes the module name if you
  trace to a class, similar to how the module name is included if you
  trace to a function or method.

* Improve error reporting of `lobster-codebeamer`, you should get way
  fewer raw exceptions and instead more helpful messages.

* Add two new parameters to `lobster-codebeamer` if your codebeamer
  instance is painfully slow: `--timeout` to increase the timeout for
  each REST query and `--query-size` to limit how many items are
  attempted to be fetched at once.

* Add support for codebeamer items without a summary. They are now
  named something like "Unnamed item 12345". These items will show up
  as problematic in the tracing report.

### 0.9.14

* The `lobster-codebeamer` tool has a new option `--ignore-ssl-errors`
  which can be used to ignore certificate validation errors.

### 0.9.13

* The `lobster-json` tool can now deal with singleton tests (i.e. in
  places where a list of tests is expected, a single test object is
  now also allowed).

### 0.9.12

* The `lobster-trlc` tool now includes the TRLC package in the
  requirement's name.

* Rewrote the `lobster-json` tool to be more robust.
  * The `lobster-json` tool now uses a new, intended to be common,
    interface for building lobster tools. These tools can now process
    files in parallel, and also allow you to specify a file containing
    a line-separated list of files to consider (if you can't specify
    all the files you want to look at on the command-line).
  * The `lobster-json` tool can now process json files where the
    outermost item is an object.
  * Removed `--include-path-in-name` flag as it is now the default for
    `lobster-json`.
  * Removed `--item-kind` flag (we always generate activities now).

### 0.9.11

* The `lobster-online-report` now supports submodules.

* The `lobster-python` is now less fragile and continues processing
  other files in the face of encoding or python parse errors.

* Fixed a crash in `lobster-python` for comments at module level.

### 0.9.10

* Expose justification mechanism for JSON files (up only).

* Expose justification mechanism for TRLC files (up, down, and
  global).

* Improve stats display in HTML report.

* The `lobster-python` tool now has special support for PyUnit tests.

* The `lobster-python` tool now has two ways to annotate classes:
  either the entire class, or each individual method.

### 0.9.9

* In the HTML report, items are now sorted in a meaningful way.

* A Tracing_Tag can now have spaces in the name, but still not in the
  namespace. This fixes a few Simulink issues where spaces in names
  are quite common.

### 0.9.8

* There is now also a monolithic wheel available
  `bmw-lobster-monolithic` which installs the same things as
  `bmw-lobster`. It is *not recommended* to use this package, unless
  you want to integrate with bazel. The reason for this is that
  `py_wheel` does not deal well with overlapping installs, and so
  having a single wheel is preferable.

### 0.9.7

* `lobster-codebeamer` now also consults the `~/.netrc` file, if
  present, as an alternative to providing authentication in the
  environment or command-line.

* Fix missing `__init__.py` files for the packages `lobster.tools`,
  `lobster.tools.trlc`, and `lobster.tools.json`.

### 0.9.6

* `lobster-report` now has an `--out` option, to bring it in line with
  the other tools

### 0.9.5

* `lobster-codebeamer` now issues better error messages if you made a
  mistake in the query id.

* `lobster-gtest` now deals with older versions of googletest which do
  not embedd file name into the XML output. These locations are either
  guessed or simply made into `<unknown source>`. Traced tests using
  the macro provided always include a file/line number; this issue
  only affects untraced tests.

### 0.9.4

* `lobster-codebeamer` can now directly import codebeamer Queries.

### 0.9.3

* Fix copy/deepcopy bug in `lobster-trlc` where bogus error messages
  could be created for extensions of types using tuples.

### 0.9.2

* New tool [lobster-trlc](packages/lobster-tool-trlc/README.md) to
  extract [TRLC
  requirements](https://github.com/bmw-software-engineering/trlc).

* New tool [lobster-json](packages/lobster-tool-json/README.md) to
  extract data from JSON files representing verification activities.

### 0.9.1

* First PyPI release of several packages

  * bmw-lobster-core (report generation)
  * bmw-lobster-tool-cpp (C/C++ tracing)
  * bmw-lobster-tool-gtest (GoogleTest tracing)
  * bmw-lobster-tool-python (Python3 tracing)
  * bmw-lobster-tool-codebeamer (Codebeamer requirements import)
  * bmw-lobster (metapackage to install all the above)

* The TRLC and JSON tools are not quite ready for PyPI release

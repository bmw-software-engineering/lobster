# LOBSTER - Lightweight Open BMW Software Traceability Evidence Report
# Copyright (C) 2026 Bayerische Motoren Werke Aktiengesellschaft (BMW AG)
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as
# published by the Free Software Foundation, either version 3 of the
# License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
# Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program. If not, see
# <https://www.gnu.org/licenses/>.

import unittest

from tests_system.lobster_python.lobster_python_system_test_case_base import (
    LobsterPythonSystemTestCaseBase,
)
from tests_system.lobster_python.\
    lobster_python_asserter import LobsterPythonTestAsserter as Asserter


class ModuleLevelAnnotationsPython(LobsterPythonSystemTestCaseBase):
    def setUp(self):
        super().setUp()
        self._test_runner = self.create_test_runner()

    def test_module_level_annotations_are_ignored_with_warning(self):
        """Annotations outside a function or class do not crash the tool."""
        OUT_FILE = "module_level_annotations.lobster"
        INPUT_FILE = "module_level_annotations.py"

        self._test_runner.declare_input_file(
            self._data_directory / INPUT_FILE)
        self._test_runner.cmd_args.files = [INPUT_FILE]
        self._test_runner.cmd_args.single = True
        self._test_runner.cmd_args.out = OUT_FILE
        self._test_runner.declare_output_file(
            self._data_directory / OUT_FILE)

        completed_process = self._test_runner.run_tool_test()
        asserter = Asserter(self, completed_process, self._test_runner)
        asserter.assertExitCode(0)
        asserter.assertStdOutNumAndFile(3, OUT_FILE)
        asserter.assertOutputFiles()
        for line, annotation in [
            (3, "# lobster-trace: req.before_first_statement"),
            (4, "# lobster-exclude: whole module annotation"),
            (13, "# lobster-trace: req.between_functions"),
            (18, "# lobster-exclude: utility class"),
        ]:
            asserter.assertInStdErr(
                f"{INPUT_FILE}:{line}: warning: ignored module-level "
                f"annotation '{annotation}'")

    def test_module_level_annotation_before_first_class(self):
        """An annotation before the first class does not crash the tool."""
        OUT_FILE = "module_level_annotation_on_class.lobster"
        INPUT_FILE = "module_level_annotation_on_class.py"

        self._test_runner.declare_input_file(
            self._data_directory / INPUT_FILE)
        self._test_runner.cmd_args.files = [INPUT_FILE]
        self._test_runner.cmd_args.single = True
        self._test_runner.cmd_args.out = OUT_FILE
        self._test_runner.declare_output_file(
            self._data_directory / OUT_FILE)

        completed_process = self._test_runner.run_tool_test()
        asserter = Asserter(self, completed_process, self._test_runner)
        asserter.assertExitCode(0)
        asserter.assertStdOutNumAndFile(1, OUT_FILE)
        asserter.assertOutputFiles()
        asserter.assertInStdErr(
            f"{INPUT_FILE}:1: warning: ignored module-level annotation "
            f"'# lobster-trace: req.first_class'")


if __name__ == "__main__":
    unittest.main()

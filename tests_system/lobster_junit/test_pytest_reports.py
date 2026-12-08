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
# You should have received a copy of the GNU Affero General Public
# License along with this program. If not, see
# <https://www.gnu.org/licenses/>.

import unittest
from tests_system.lobster_junit.lobster_junit_system_test_case_base import (
    LobsterJunitSystemTestCaseBase,
)
from tests_system.lobster_junit.lobster_junit_asserter import (
    LobsterJunitAsserter as Asserter,
)


class PytestReportsTest(LobsterJunitSystemTestCaseBase):
    def setUp(self):
        super().setUp()
        self._test_runner = self.create_test_runner()

    def _run(self, report: str, out_file: str):
        self._test_runner.declare_input_file(self._data_directory / report)
        self._test_runner.cmd_args.files = [report]
        self._test_runner.cmd_args.out = out_file
        self._test_runner.declare_output_file(self._data_directory / out_file)
        completed_process = self._test_runner.run_tool_test()
        return Asserter(self, completed_process, self._test_runner)

    def test_pytest_report_items(self):
        """Test the items of a pytest report."""
        # lobster-trace: junit_req.One_Item_Per_Test_Case
        # lobster-trace: junit_req.Item_Tag
        # lobster-trace: junit_req.Item_Framework
        # lobster-trace: junit_req.Item_Status
        # lobster-trace: junit_req.Item_References
        # lobster-trace: junit_req.Item_Location
        # lobster-trace: junit_req.Item_Text_From_Properties
        # lobster-trace: UseCases.Junit_Status_From_Report
        # lobster-trace: UseCases.Junit_Data_From_Report
        # GIVEN a pytest report (junit_family=xunit1) with passed, failed,
        # errored, skipped and parametrized tests, tests in a class, tests
        # following the Given/When/Then naming convention, and one test which
        # records a Given property
        # WHEN the tool is run
        asserter = self._run(
            "pytest_report.xml", "pytest_report.lobster"
        )

        # THEN there is one item per test case with the expected tag, framework,
        # status, references, 1-based location and text
        asserter.assertNoStdErrText()
        asserter.assertStdOutNumAndFile(8, "pytest_report.lobster")
        asserter.assertExitCode(0)
        asserter.assertOutputFiles()

    def test_pytest_report_without_file_and_line(self):
        """Test items of a pytest report which has no file and line attributes."""
        # lobster-trace: junit_req.Item_Location
        # lobster-trace: UseCases.Junit_Data_From_Report
        # GIVEN a pytest report written with pytest's default junit_family
        # (xunit2), which has no file and line attributes

        # WHEN the tool is run
        asserter = self._run(
            "pytest_report_without_location.xml",
            "pytest_report_without_location.lobster",
        )

        # THEN the items have an unknown location
        asserter.assertNoStdErrText()
        asserter.assertStdOutNumAndFile(8, "pytest_report_without_location.lobster")
        asserter.assertExitCode(0)
        asserter.assertOutputFiles()


if __name__ == "__main__":
    unittest.main()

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

import json
import unittest
from tests_system.lobster_junit.lobster_junit_system_test_case_base import (
    LobsterJunitSystemTestCaseBase,
)
from tests_system.lobster_junit.lobster_junit_asserter import (
    LobsterJunitAsserter as Asserter,
)


class JunitReportsTest(LobsterJunitSystemTestCaseBase):
    def test_junit_report_items(self):
        """Test the items of a JUnit report of a framework without own reader."""
        # lobster-trace: junit_req.One_Item_Per_Test_Case
        # lobster-trace: junit_req.Item_Tag
        # lobster-trace: junit_req.Item_Framework
        # lobster-trace: junit_req.Item_Status
        # lobster-trace: junit_req.Item_Location
        # lobster-trace: UseCases.Junit_Status_From_Report
        # lobster-trace: UseCases.Junit_Data_From_Report
        # GIVEN a JUnit report with nested test suites, a test case with an empty
        # classname, an errored and a skipped test case, and a test case whose
        # location is overridden by properties
        test_runner = self.create_test_runner()
        test_runner.declare_input_file(self._data_directory / "junit_report.xml")
        test_runner.cmd_args.files = ["junit_report.xml"]
        test_runner.cmd_args.out = "junit_report.lobster"
        test_runner.declare_output_file(self._data_directory / "junit_report.lobster")

        # WHEN the tool is run
        completed_process = test_runner.run_tool_test()

        # THEN the test cases of the outer suite come before those of the nested
        # suite, the empty classname is replaced by the suite name, the framework
        # is JUnit, the line is not shifted, and the properties override the
        # location
        asserter = Asserter(self, completed_process, test_runner)
        asserter.assertNoStdErrText()
        asserter.assertStdOutNumAndFile(4, "junit_report.lobster")
        asserter.assertExitCode(0)
        asserter.assertOutputFiles()

    def test_legacy_pytest_and_bazel_fallback(self):
        """Test a legacy pytest report and the Bazel report of a crashed test."""
        # lobster-trace: UseCases.Junit_Status_From_Report
        # lobster-trace: UseCases.Junit_Data_From_Report
        # lobster-trace: junit_req.Report_Input_Order
        # lobster-trace: junit_req.GoogleTest_Report_Items
        # GIVEN a pytest report with an unnamed testsuites root, and a report
        # which Bazel generated for a crashed test, in this order
        runner = self.create_test_runner()
        for report in ("pytest_legacy.xml", "bazel_fallback.xml"):
            runner.declare_input_file(self._data_directory / report)
        runner.cmd_args.files = ["pytest_legacy.xml", "bazel_fallback.xml"]

        # WHEN the tool is run
        result = runner.run_tool_test()

        # THEN the pytest report is read as pytest report, the Bazel report as
        # JUnit report with the failed status, and the items are in input order
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        data = json.loads(result.stdout)["data"]
        self.assertEqual(
            [item["tag"] for item in data],
            ["junit pkg/test:pkg/test", "junit test_stack:test_pop"],
        )
        items = {item["tag"]: item for item in data}
        self.assertEqual(items["junit pkg/test:pkg/test"]["status"], "fail")
        pytest_item = items["junit test_stack:test_pop"]
        self.assertEqual(pytest_item["framework"], "pytest")
        self.assertEqual(pytest_item["location"]["line"], 5)

    def test_malformed_xml(self):
        """Test that a malformed XML file is reported and fails the tool."""
        # lobster-trace: junit_req.Malformed_Xml_Reported
        # GIVEN a malformed XML file
        runner = self.create_test_runner()
        runner.declare_input_file(self._data_directory / "malformed.xml")
        runner.cmd_args.files = ["malformed.xml"]

        # WHEN the tool is run
        result = runner.run_tool_test()

        # THEN the filename and the parsing error are reported, and the tool fails
        self.assertEqual(result.returncode, 1)
        self.assertIn("malformed.xml", result.stderr)
        self.assertIn("invalid XML", result.stderr)


if __name__ == "__main__":
    unittest.main()

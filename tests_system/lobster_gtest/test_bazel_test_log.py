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

from tests_system.lobster_gtest.lobster_gtest_system_test_case_base import (
    LobsterGtestSystemTestCaseBase,
)


class BazelTestLogTest(LobsterGtestSystemTestCaseBase):
    def test_report_with_bazel_test_log_is_ignored(self):
        """Test that the XML report which Bazel generates is ignored."""
        # lobster-trace: gtest_req.Bazel_Test_Log_Reports_Ignored
        # lobster-trace: UseCases.Gtest_Data_From_Report
        # GIVEN an XML report which Bazel generated for a test that crashed, and
        # which has a test case with a status attribute and a Bazel test log
        runner = self.create_test_runner()
        runner.declare_input_file(self._data_directory / "bazel_test_log.xml")
        runner.cmd_args.files = ["bazel_test_log.xml"]

        # WHEN the tool is run
        result = runner.run_tool_test()

        # THEN no item is written, nothing is printed to stderr, and the tool
        # succeeds
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertEqual(json.loads(result.stdout)["data"], [])


if __name__ == "__main__":
    unittest.main()

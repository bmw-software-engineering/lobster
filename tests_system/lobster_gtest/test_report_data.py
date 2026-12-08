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


class ReportDataTest(LobsterGtestSystemTestCaseBase):
    def test_report_data(self):
        # lobster-trace: UseCases.Gtest_Data_From_Report
        # lobster-trace: UseCases.Gtest_Status_From_Report
        # lobster-trace: gtest_req.Gtest_Test_Status
        runner = self.create_test_runner()
        runner.declare_input_file(self._data_directory / "status_report.xml")
        runner.cmd_args.files = ["status_report.xml"]
        result = runner.run_tool_test()

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        items = {item["tag"]: item for item in json.loads(result.stdout)["data"]}
        self.assertEqual(
            {tag: item["status"] for tag, item in items.items()},
            {
                "gtest Stack:passes": "ok",
                "gtest Stack:fails": "fail",
                "gtest Stack:errors": "fail",
                "gtest Stack:skipped": "not run",
                "gtest Stack:disabled": "not run",
            },
        )
        item = items["gtest Stack:passes"]
        self.assertEqual(item["refs"], ["req stack.first", "req stack.second"])
        self.assertEqual(item["text"], ":Given: an empty stack")
        self.assertEqual(item["location"]["file"], "stack.cpp")
        self.assertEqual(item["location"]["line"], 12)


if __name__ == "__main__":
    unittest.main()

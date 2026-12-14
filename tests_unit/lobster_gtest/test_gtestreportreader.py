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
import xml.etree.ElementTree as ET

from lobster.common.test_report.gtestreportreader import GtestReportReader


class GtestReportReaderTest(unittest.TestCase):
    def test_accepts_reports_with_test_case_status(self):
        """Test that only reports with a test case status are accepted."""
        # lobster-trace: gtest_req.Gtest_Accepts_Reports_With_Test_Case_Status
        # GIVEN a GoogleTest report, JUnit reports without status, and other XML
        # WHEN accepts is called
        # THEN only the testsuites root with a test case status is accepted
        for xml, expected in (
            (
                '<testsuites><testsuite name="s"><testcase name="t" status="run"/>'
                "</testsuite></testsuites>",
                True,
            ),
            (
                '<testsuites><testsuite name="s"><testcase name="t"/></testsuite>'
                "</testsuites>",
                False,
            ),
            (
                '<testsuite name="s"><testcase name="t" status="run"/></testsuite>',
                False,
            ),
            ("<testsuites/>", False),
            ("<project/>", False),
        ):
            with self.subTest(xml):
                self.assertEqual(
                    GtestReportReader.accepts(ET.fromstring(xml)), expected
                )

    def test_accepts_rejects_bazel_test_log(self):
        """Test that the Bazel report of a crashed test is not accepted."""
        # lobster-trace: gtest_req.Gtest_Accepts_Reports_With_Test_Case_Status
        # GIVEN a report with a test case status and a system-out which starts
        # with the Bazel test log marker, and one with another system-out
        # WHEN accepts is called
        # THEN only the report without the Bazel test log is accepted
        for log, expected in (
            ("Generated test.log (if the file is not UTF-8)", False),
            ("\n  Generated test.log (if the file is not UTF-8)", False),
            ("output of the test", True),
        ):
            with self.subTest(log):
                root = ET.fromstring(
                    '<testsuites><testsuite name="s">'
                    '<testcase name="t" status="run"/>'
                    f"<system-out>{log}</system-out>"
                    "</testsuite></testsuites>"
                )
                self.assertEqual(GtestReportReader.accepts(root), expected)

    def test_status_from_report(self):
        """Test that each status condition determines the status on its own."""
        # lobster-trace: gtest_req.Gtest_Status_From_Report
        # GIVEN test cases which are run, not run, skipped in one of three ways,
        # failed or errored
        # WHEN the report is read
        # THEN the status is not run for a status other than run, a result of
        # skipped or a skipped element, fail for a failure or error, and ok
        # otherwise
        for attributes, children, expected in (
            ('status="run"', "", "ok"),
            ('status="notrun"', "", "not run"),
            ('status="run" result="skipped"', "", "not run"),
            ('status="run"', "<skipped/>", "not run"),
            ('status="run"', "<failure/>", "fail"),
            ('status="run"', "<error/>", "fail"),
        ):
            with self.subTest(attributes=attributes, children=children):
                root = ET.fromstring(
                    '<testsuites><testsuite name="s">'
                    f'<testcase name="t" {attributes}>{children}</testcase>'
                    "</testsuite></testsuites>"
                )
                [item] = GtestReportReader().read(root)
                self.assertEqual(item.status, expected)


if __name__ == "__main__":
    unittest.main()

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

import contextlib
import io
import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from lobster.common.test_report.gtestreportreader import GtestReportReader
from lobster.common.test_report.junitreportreader import JunitReportReader
from lobster.common.test_report.pytestreportreader import PytestReportReader
from lobster.tools.junit.junit import JunitTool
from lobster.tools.junit.junit import main


class ReaderSelectionTest(unittest.TestCase):
    def test_lobster_junit_selects_first_accepting_reader(self):
        """Test which reader lobster-junit selects for which report."""
        # lobster-trace: junit_req.Reader_Selected_Per_Report
        # GIVEN lobster-junit
        tool = JunitTool()

        # WHEN a reader is selected for a GoogleTest, pytest, JUnit and other report
        # THEN the first reader in the order GoogleTest, pytest, JUnit which
        # accepts the report is selected, and none for the other report
        for xml, expected in (
            (
                '<testsuites name="pytest tests"><testsuite name="s">'
                '<testcase name="t" status="run"/></testsuite></testsuites>',
                GtestReportReader,
            ),
            ('<testsuites name="pytest tests"/>', PytestReportReader),
            ('<testsuites name="All tests"/>', JunitReportReader),
            ("<project/>", None),
        ):
            with self.subTest(xml):
                # pylint: disable=protected-access
                self.assertIs(tool._select_reader(ET.fromstring(xml)), expected)

    def test_bazel_fallback_failure_is_not_google_test(self):
        # lobster-trace: junit_req.Junit_Status_From_Child_Elements
        root = ET.fromstring(
            '<testsuites><testsuite name="pkg/test">'
            '<testcase name="pkg/test" status="run" classname="">'
            '<error message="failed"/></testcase>'
            '<system-out>Generated test.log (if the file is not UTF-8)</system-out>'
            '</testsuite></testsuites>'
        )
        self.assertFalse(GtestReportReader.accepts(root))
        [item] = JunitReportReader().read(root)
        self.assertEqual(item.status, "fail")

    def test_legacy_pytest_location(self):
        # lobster-trace: junit_req.Pytest_Accepts_Pytest_Root
        # lobster-trace: junit_req.Pytest_Source_Line_Is_One_Based
        root = ET.fromstring(
            '<testsuites><testsuite name="pytest">'
            '<testcase name="test_one" classname="test_a" file="a.py" line="4"/>'
            '</testsuite></testsuites>'
        )
        self.assertTrue(PytestReportReader.accepts(root))
        [item] = PytestReportReader().read(root)
        self.assertEqual(item.location.line, 5)

    def test_input_order_is_stable(self):
        # lobster-trace: junit_req.Reports_Ordered_By_Path
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            for name in ("b", "a"):
                (path / f"{name}.xml").write_text(
                    f'<testsuite name="s"><testcase name="{name}"/></testsuite>',
                    encoding="UTF-8",
                )
            stdout = io.StringIO()
            with contextlib.redirect_stdout(stdout):
                result = main([directory])
            self.assertEqual(result, 0)
            data = json.loads(stdout.getvalue())["data"]
            self.assertEqual([item["tag"] for item in data], ["junit s:a", "junit s:b"])

    def test_invalid_xml_fails_with_filename(self):
        # lobster-trace: junit_req.Invalid_Xml_Reported
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.xml"
            path.write_text("<testsuite>", encoding="UTF-8")
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr):
                result = main([str(path)])
            self.assertEqual(result, 1)
            self.assertIn(str(path.resolve()), stderr.getvalue())
            self.assertIn("invalid XML", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()

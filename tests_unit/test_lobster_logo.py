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
from pathlib import Path


class LobsterLogoTests(unittest.TestCase):
    def test_svg_is_well_formed_xml(self):
        # GIVEN the SVG logo's path
        logo_path = (
            Path(__file__).resolve().parents[1]
            / "documentation"
            / "lobster-logo.svg"
        )

        # WHEN the SVG is parsed as XML
        ET.parse(logo_path)

        # THEN parsing shall complete without raising an XML error.
        # This means the SVG file is well-formed XML.


if __name__ == "__main__":
    unittest.main()

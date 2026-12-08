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

import os

import pytest


def test_pytest_record_property(record_property):
    record_property("lobster-tracing", "stack.pytest")
    assert True


if __name__ == "__main__":
    raise SystemExit(pytest.main([
        __file__,
        "-o", "junit_family=xunit1",
        f"--junitxml={os.environ['XML_OUTPUT_FILE']}",
    ]))

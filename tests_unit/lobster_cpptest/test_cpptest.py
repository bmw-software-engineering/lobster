# LOBSTER - Lightweight Open BMW Software Traceability Evidence Report
# Copyright (C) 2024-2025 Bayerische Motoren Werke Aktiengesellschaft (BMW AG)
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
import json
import unittest
from os.path import dirname
from pathlib import Path

from lobster.common.exceptions import LOBSTER_Exception
from lobster.tools.cpptest.cpptest import (
    OUTPUT_FILE,
    CODEBEAMER_URL,
    KIND,
    FILES,
    Config,
    collect_test_cases_from_test_files,
    get_test_file_list,
    run_lobster_cpptest,
    parse_config_file,
)
from lobster.tools.cpptest.constants import Constants
from lobster.tools.cpptest.requirements_parser import ParserForRequirements
from tests_unit.temp_content_file import TempContentFile


class LobsterCpptestTests(unittest.TestCase):
    # unit tests for lobster-cpptest

    def setUp(self):
        self.lobster_generator = Constants.LOBSTER_GENERATOR
        self.unit_test_lobster_file = 'unit_tests.lobster'
        self.component_test_lobster_file = 'component_tests.lobster'
        self.test_fake_dir = str(Path(dirname(__file__), "not_existing"))
        self.test_data_dir = str(Path(dirname(__file__), "data"))
        self.test_case_file = str(Path(dirname(__file__), "data", "test_case.cpp"))
        self.test_config_1 = str(Path(dirname(__file__), "data", "cpptest-config_1.yaml"))
        self.test_config_2 = str(Path(dirname(__file__), "data", "cpptest-config_2.yaml"))

        self.output_file_name = f'{self.lobster_generator}_{os.path.basename(self.test_case_file)}'
        self.output_file_name = self.output_file_name.replace('.', '_')
        self.output_file_name += '.lobster'

        self.output_fake_file_name = f'{self.lobster_generator}_{os.path.basename(self.test_fake_dir)}'
        self.output_fake_file_name = self.output_fake_file_name.replace('.', '_')
        self.output_fake_file_name += '.lobster'

        self.output_data_file_name = f'{self.lobster_generator}_{os.path.basename(self.test_data_dir)}'
        self.output_data_file_name = self.output_data_file_name.replace('.', '_')
        self.output_data_file_name += '.lobster'

        self.output_file_names = [self.output_file_name, self.output_fake_file_name,
                                  self.output_data_file_name, self.unit_test_lobster_file,
                                  self.component_test_lobster_file]

    def test_collect_test_cases_from_test_files(self):
        # lobster-trace: cpptest_req.Collect_Test_Cases_Parses_Requirement_Tags
        test_case_list = \
            collect_test_cases_from_test_files(
                test_file_list=[self.test_case_file],
                codebeamer_url='https://codebeamer.company.net/cb'
            )

        expected_requirements = ['CB-#0814', 'CB-#0815', 'CB-#0816', 'CB-#0817',
                                 'CB-#0818', 'CB-#0819', 'CB-#0820', 'CB-#0822',
                                 'CB-#0821']
        self.assertIsInstance(test_case_list, list)
        self.assertEqual(46, len(test_case_list))
        self.assertEqual(expected_requirements, test_case_list[-1].requirements)

    def test_parse_config_file(self):
        # lobster-trace: cpptest_req.Parse_Config_File_Returns_Config_Fields
        config = parse_config_file(self.test_config_2)
        self.assertIsNotNone(config)
        self.assertIsInstance(config, Config)
        self.assertEqual(4, len(vars(config)))
        self.assertEqual(
            [CODEBEAMER_URL, KIND, FILES, OUTPUT_FILE],
            list(vars(config))
)

    def test_get_test_file_list(self):
        # lobster-trace: cpptest_req.Get_Test_File_List_Searches_Directories
        file_dir_list = [self.test_data_dir]
        extension_list = [".cpp", ".cc", ".c", ".h"]

        test_file_list = \
            get_test_file_list(
                file_dir_list=file_dir_list,
                extension_list=extension_list
            )

        self.assertIsNotNone(test_file_list)
        self.assertIsInstance(test_file_list, list)
        self.assertEqual(1, len(test_file_list))
        self.assertTrue(self.test_case_file in test_file_list)

    def test_get_test_file_list_no_file_with_matching_extension(self):
        # lobster-trace: cpptest_req.Get_Test_File_List_Raises_When_No_Match
        file_dir_list = [self.test_data_dir]
        extension_list = [".xyz"]

        with self.assertRaises(Exception) as test_get_test_file_list:
            test_file_list = \
                get_test_file_list(
                    file_dir_list=file_dir_list,
                    extension_list=extension_list
                )

            self.assertIsNone(test_file_list)

        exception_string = str(test_get_test_file_list.exception)
        self.assertEqual(f'"{file_dir_list}" does not contain any test file.', exception_string)

    def test_get_test_file_list_not_existing_file_dir(self):
        # lobster-trace: cpptest_req.Get_Test_File_List_Raises_On_Invalid_Path
        file_dir_list = [self.test_fake_dir]
        extension_list = [".cpp", ".cc", ".c", ".h"]

        with self.assertRaises(Exception) as test_get_test_file_list:
            test_file_list = \
                get_test_file_list(
                    file_dir_list=file_dir_list,
                    extension_list=extension_list
                )

            self.assertIsNone(test_file_list)

        exception_string = str(test_get_test_file_list.exception)
        self.assertEqual(f'"{self.test_fake_dir}" is not a file or directory.', exception_string)

    def test_single_file(self):
        # lobster-trace: cpptest_req.Run_Lobster_Cpptest_Processes_Single_File

        if os.path.exists(self.output_file_name):
            os.remove(self.output_file_name)

        file_exists = os.path.exists(self.output_file_name)
        self.assertFalse(file_exists)

        config = Config(
            files=[self.test_case_file],
            codebeamer_url="https://codebeamer.com",
            kind="req",
            output_file=self.output_file_name
        )

        run_lobster_cpptest(
            config=config
        )

        file_exists = os.path.exists(self.output_file_name)
        self.assertTrue(file_exists)

        # Open and read the JSON output file to validate all file paths are absolute
        with open(self.output_file_name, 'r', encoding="UTF-8") as output_file:
            data = json.load(output_file)
            tag_list = data.get('data')

            for tag in tag_list:
                file_name = tag.get('location').get('file')
                self.assertTrue(os.path.isabs(file_name))

    def test_single_directory(self):
        # lobster-trace: cpptest_req.Run_Lobster_Cpptest_Processes_Single_Directory

        if os.path.exists(self.output_data_file_name):
            os.remove(self.output_data_file_name)

        file_exists = os.path.exists(self.output_data_file_name)
        self.assertFalse(file_exists)

        config = Config(
            files=[self.test_data_dir],
            codebeamer_url="https://codebeamer.com",
            kind="req",
            output_file=self.output_data_file_name
        )

        run_lobster_cpptest(
            config=config
        )

        file_exists = os.path.exists(self.output_data_file_name)
        self.assertTrue(file_exists)

    def test_not_existing_file_dir(self):
        # lobster-trace: cpptest_req.Run_Lobster_Cpptest_Raises_On_Invalid_Path

        if os.path.exists(self.output_fake_file_name):
            os.remove(self.output_fake_file_name)

        file_exists = os.path.exists(self.output_fake_file_name)
        self.assertFalse(file_exists)

        config = Config(
            files=[self.test_fake_dir],
            codebeamer_url="https://codebeamer.com",
            kind="req",
            output_file=self.output_file_name
        )

        with self.assertRaises(Exception) as wrapper:
            run_lobster_cpptest(
                config=config
            )

        exception_string = str(wrapper.exception)
        self.assertEqual(f'"{self.test_fake_dir}" is not a file or directory.', exception_string)

        file_exists = os.path.exists(self.output_fake_file_name)
        self.assertFalse(file_exists)

    def test_separate_output_config(self):
        # lobster-trace: cpptest_req.Run_Lobster_Cpptest_Separates_Referenced_And_Orphan_Items
        config: Config = parse_config_file(self.test_config_2)
        config.files = [self.test_case_file]

        run_lobster_cpptest(
            config=config
        )

        self.assertEqual(os.path.exists(self.unit_test_lobster_file), True)

        with open(self.unit_test_lobster_file, "r", encoding="UTF-8") as unit_test_file:
            unit_test_lobster_file_dict = json.loads(unit_test_file.read())

        unit_test_lobster_items = []
        orphan_test_lobster_items = []
        lobster_items = unit_test_lobster_file_dict.get('data')
        self.assertIsNotNone(lobster_items)
        self.assertIsInstance(lobster_items, list)
        self.assertEqual(46, len(lobster_items))

        for lobster_item in lobster_items:
            if 'refs' in lobster_item.keys():
                unit_test_lobster_items.append(lobster_item)
            else:
                orphan_test_lobster_items.append(lobster_item)

        self.assertIsNotNone(unit_test_lobster_items)
        self.assertIsInstance(unit_test_lobster_items, list)
        self.assertEqual(10, len(unit_test_lobster_items))

        self.assertIsNotNone(orphan_test_lobster_items)
        self.assertIsInstance(orphan_test_lobster_items, list)
        self.assertEqual(36, len(orphan_test_lobster_items))

        # just check a few refs from the written unit test lobster items
        expected_unit_test_refs_dicts = {
            'cpp test_case.cpp:1:RequirementAsComments:70':
                ['req 0815', 'req 0816'],
            'cpp test_case.cpp:1:Requirement:64':
                ['req 0815']
        }

        for lobster_item in unit_test_lobster_items:
            self.assertIsNotNone(lobster_item)
            self.assertIsInstance(lobster_item, dict)
            file_name = lobster_item.get('location').get('file')
            self.assertTrue(os.path.isabs(file_name))
            tag = lobster_item.get('tag')
            refs = lobster_item.get('refs')
            self.assertIsInstance(refs, list)
            if tag in expected_unit_test_refs_dicts:
                expected_refs = expected_unit_test_refs_dicts.get(tag)
                self.assertListEqual(expected_refs, refs)

    def test_test_case_parsing(self):
        """
        Verify that the test case parsing is working correctly
        The whole TestCase class is tested as one since the test_file contains all possible
        variant of an allowed test case implementation
        """
        # lobster-trace: cpptest_req.TestCase_Recognizes_Supported_Macros_And_Definition_Range
        # lobster-trace: cpptest_req.TestCase_Parses_Requirement_Tags
        # lobster-trace: cpptest_req.TestCase_Parses_Required_By_Tags
        # lobster-trace: cpptest_req.TestCase_Parses_Test_And_Brief_Tags
        # lobster-trace: cpptest_req.TestCase_Parses_Testmethods_Tag_Filters_Invalid
        # lobster-trace: cpptest_req.TestCase_Parses_Version_Tag_Pads_To_Requirement_Count
        codebeamer_url = "https://codebeamer.com"
        expect = [
            # Verify that test macros, test suite, test name and documentation comments are correctly parsed
            {"suite": "TestMacrosTest", "test_name": "TestPInstance",
             "docu_start": 3, "docu_end": 3, "def_start": 3, "def_end": 3},
            {"suite": "TestMacrosTest", "test_name": "TestTest",
             "docu_start": 4, "docu_end": 4, "def_start": 4, "def_end": 4},
            {"suite": "TestMacrosTest1", "test_name": "TestTestF",
             "docu_start": 5, "docu_end": 5, "def_start": 5, "def_end": 5},
            {"suite": "TestMacrosTest1", "test_name": "TestTestP",
             "docu_start": 6, "docu_end": 6, "def_start": 6, "def_end": 6},
            {"suite": "TestMacrosTest2", "test_name": "TestTypedTest",
             "docu_start": 7, "docu_end": 7, "def_start": 7, "def_end": 7},
            {"suite": "TestMacrosTest2", "test_name": "TestTypedTestP",
             "docu_start": 8, "docu_end": 8, "def_start": 8, "def_end": 8},
            {"suite": "TestMacrosTest2", "test_name": "TestTypedTestSuite",
             "docu_start": 9, "docu_end": 9, "def_start": 9, "def_end": 9},
            {"suite": "TestMacrosTest3", "test_name": "TestFInstance",
             "docu_start": 10, "docu_end": 10, "def_start": 10, "def_end": 10},
            # Verify that test implementation is correctly parsed (def_start, def_end)
            {"suite": "ImplementationTest", "test_name": "TestMultiLine",
             "docu_start": 14, "docu_end": 14, "def_start": 14, "def_end": 17},
            {"suite": "ImplementationTest", "test_name": "EmptyImplementation",
             "docu_start": 19,  "docu_end": 19, "def_start": 19, "def_end": 19},
            {"suite": "ImplementationTest", "test_name": "ImplementationMultipleLines",
             "docu_start": 21, "docu_end": 21, "def_start": 21, "def_end": 23},
            {"suite": "ImplementationTest", "test_name": "MultipleLinesWithComments",
             "docu_start": 25, "docu_end": 25, "def_start": 25, "def_end": 30},
            # Verify that the test tag is correctly parsed
            {"suite": "TestTagTest", "test": "foo1", "test_name": "TestTagInOnline"},
            {"suite": "TestTagTest", "test": "foo2", "test_name": "TestTagPrecededByComment"},
            {"suite": "TestTagTest", "test": "foo3", "test_name": "TestTagFollowedByComment"},
            {"suite": "TestTagTest", "test": "foo4", "test_name": "TestTagWithCommentsAround"},
            {"suite": "TestTagTest", "test": "lorem ipsum", "test_name": "TestTagAsText"},
            # Verify that the brief tag is correctly parsed
            {"suite": "BriefTagTest", "brief": "Some nasty bug1", "test_name": "BriefTagInOnline"},
            {"suite": "BriefTagTest", "brief": "This is a brief field with a long description",
             "test_name": "BriefTagMultipleLines"},
            # Verify that the requirement tags are correctly parsed
            {"suite": "RequirementTagTest", "test_name": "Requirement",
             "req": ["CB-#0815"]},
            {"suite": "RequirementTagTest1", "test_name": "RequirementAsOneLineComments",
             "req": ["CB-#0815", "CB-#0816"]},
            {"suite": "RequirementTagTest1", "test_name": "RequirementAsComments",
             "req": ["CB-#0815", "CB-#0816"]},
            {"suite": "RequirementTagTest1", "test_name": "RequirementsAsMultipleComments",
             "req": ["CB-#0815", "CB-#0816", "CB-#0817", "CB-#0818", "CB-#0819", "CB-#0820"]},
            {"suite": "RequirementTagTest2", "test_name": "URLRequirement",
             "req": []},
            {"suite": "RequirementTagTest2", "test_name": "URLRequirementsCommaSeparated",
             "req": []},
            {"suite": "RequirementTagTest2", "test_name": "URLRequirementsAsCommentsSpaceSeparated",
             "req": []},
            {"suite": "RequirementTagTest2", "test_name": "MultipleURLRequirements",
             "req": []},
            {"suite": "RequirementTagTest3", "test_name": "MixedRequirements",
             "req": ["CB-#0816"]},
            {"suite": "RequirementTagTest4", "test_name": "InvalidRequirement",
             "req": []},
            {"suite": "RequirementTagTest4", "test_name": "MissingRequirementReference",
             "req": []},
            # Verify that the required-by tag is correctly parsed
            {"suite": "RequirementByTest1", "test_name": "RequiredByWithAt",
             "req_by": ["FOO0::BAR0"]},
            {"suite": "RequirementByTest1", "test_name": "MultipleRequiredByCommaSeparated",
             "req_by": ["FOO0::BAR0", "FOO1::BAR1"]},
            {"suite": "RequirementByTest1", "test_name": "MultipleRequiredByAsComments",
             "req_by": ["FOO0::BAR0", "FOO1::BAR1", "FOO2::BAR2", "FOO3::BAR3", "FOO4::BAR4", "FOO5::BAR5",
                        "FOO6::BAR6", "FOO7::BAR7", "FOO8::BAR8"]},
            {"suite": "RequirementByTest2", "test_name": "RequiredByWithNewLines",
             "req_by": ["FOO0::BAR0", "FOO1::BAR1", "FOO2::BAR2", "FOO3::BAR3", "FOO4::BAR4", "FOO5::BAR5",
                        "FOO6::BAR6", "FOO7::BAR7", "FOO8::BAR8"]},
            # Verify that the test methods tag is correctly parsed
            {"suite": "TestMethodsTagTest", "test_name": "TestMethod",
             "testmethods": ["TM_REQUIREMENT"]},
            {"suite": "TestMethodsTagTest2", "test_name": "TestMethodAsCommentsSpaceSeparated",
             "testmethods": ["TM_PAIRWISE", "TM_BOUNDARY"]},
            {"suite": "TestMethodsTagTest2", "test_name": "TestMethodAsCommentsCommaSeparated",
             "testmethods": ["TM_REQUIREMENT", "TM_EQUIVALENCE"]},
            {"suite": "TestMethodsTagTest3", "test_name": "InvalidTestMethod", "testmethods": []},
            {"suite": "TestMethodsTagTest4", "test_name": "MissingTestMethod", "testmethods": []},
            # Verify that the version tag is correctly parsed
            {"suite": "VersionTagTest", "test_name": "VersionTagTestInOnline", "version": ["1"]},
            {
                "suite": "VersionTagTest",
                "test_name": "MultipleVersionTagTestInOnline",
                "version": ["1", "42"],
            },
            {"suite": "VersionTagTest", "test_name": "MoreVersionsThanRequirements", "version": ["12", "70"],
             "req": ["CB-#0815"]},
            {"suite": "VersionTagTest", "test_name": "MoreRequirementsThanVersions", "version": ["28", "28"],
             "req": ["CB-#0815", "CB-#0816"]},
            {"suite": "VersionTagTest", "test_name": "VersionSpaceSeparated", "version": ["28", "99"],
             "req": ["CB-#123", "CB-#456"]},
            # Verify that all at once is correctly parsed
            {"suite": "AllTogetherTest", "test_name": "ImplementationMultipleLines",
             "docu_start": 207, "docu_end": 214, "def_start": 215, "def_end": 217, "version": ["42", "2"],
             "test": "foo", "brief": "this test tests something",
             "req": ["CB-#0815", "CB-#0816"],
             "req_by": ["FOO0::BAR0"], "testmethods": ["TM_BOUNDARY", "TM_REQUIREMENT"]},
            {"suite": "RequirementTest1", "test_name": "TestMultipleComments",
             "docu_start": 238, "docu_end": 253, "def_start": 254, "def_end": 254}
        ]

        test_cases = ParserForRequirements.collect_test_cases(self.test_case_file, codebeamer_url)
        self.assertEqual(len(test_cases), 46)

        for i, expectation in enumerate(expect):
            self.assertEqual(test_cases[i].file_name, self.test_case_file)
            self.assertEqual(test_cases[i].suite_name, expectation["suite"])
            self.assertEqual(test_cases[i].test_name, expectation["test_name"])
            if "docu_start" in expectation:
                self.assertEqual(
                    test_cases[i].docu_start_line,
                    expectation["docu_start"],
                    f"docu_start does not match for test_name {test_cases[i].test_name}",
                )
                self.assertEqual(
                    test_cases[i].docu_end_line,
                    expectation["docu_end"],
                    f"docu_end does not match for test_name {test_cases[i].test_name}",
                )
                self.assertEqual(
                    test_cases[i].definition_start_line,
                    expectation["def_start"],
                    f"def_start does not match for test_name {test_cases[i].test_name}",
                )
                self.assertEqual(
                    test_cases[i].definition_end_line,
                    expectation["def_end"],
                    f"def_end does not match for test_name {test_cases[i].test_name}",
                )
            if "req" in expectation:
                self.assertEqual(
                    test_cases[i].requirements,
                    expectation["req"],
                    f"req does not match for test_name {test_cases[i].test_name}",
                )
            if "req_by" in expectation:
                self.assertEqual(
                    test_cases[i].required_by,
                    expectation["req_by"],
                    f"req_by does not match for test_name {test_cases[i].test_name}",
                )
            if "version" in expectation:
                self.assertEqual(
                    test_cases[i].version_id,
                    expectation["version"],
                    f"version does not match for test_name {test_cases[i].test_name}",
                )
            if "test" in expectation:
                self.assertEqual(
                    test_cases[i].test,
                    expectation["test"],
                    f"test does not match for test_name {test_cases[i].test_name}",
                )
            if "testmethods" in expectation:
                self.assertEqual(
                    test_cases[i].testmethods,
                    expectation["testmethods"],
                    f"testmethods does not match for test_name {test_cases[i].test_name}",
                )
            if "brief" in expectation:
                self.assertEqual(
                    test_cases[i].brief,
                    expectation["brief"],
                    f"brief does not match for test_name {test_cases[i].test_name}",
                )

    def tearDown(self):
        for output_file in self.output_file_names:
            if os.path.exists(output_file):
                os.remove(output_file)


class DocumentationRangeTest(unittest.TestCase):
    def _parse(self, content):
        with TempContentFile(content) as file:
            return ParserForRequirements.collect_test_cases(file)

    def test_requirements_of_previous_test_are_not_collected(self):
        # lobster-trace: cpptest_req.TestCase_Parses_Requirement_Tags
        for first_test in (
                "TEST(Suite, First) { EXPECT_EQ(*pointer, 1); }",
                "TEST(Suite, First) { EXPECT_EQ(2 * 3, 6); }",
                "TEST(Suite, First) {}  // trailing comment",
                "TEST(Suite, First) {}  /* trailing comment */",
        ):
            with self.subTest(first_test=first_test):
                test_cases = self._parse(
                    "#include <gtest/gtest.h>\n"
                    "/// @requirement CB-#1\n"
                    f"{first_test}\n"
                    "/// @requirement CB-#2\n"
                    "TEST(Suite, Second) {}\n"
                )
                self.assertEqual(
                    [["CB-#1"], ["CB-#2"]],
                    [test_case.requirements for test_case in test_cases],
                )
                self.assertEqual(
                    [2, 4],
                    [test_case.docu_start_line for test_case in test_cases],
                )

    def test_block_comment_closed_on_text_line(self):
        # lobster-trace: cpptest_req.TestCase_Parses_Requirement_Tags
        test_cases = self._parse(
            "/** @brief some test\n"
            "    @requirement CB-#1 */\n"
            "TEST(Suite, First) {}\n"
        )
        self.assertEqual(["CB-#1"], test_cases[0].requirements)


class ParseConfigFileErrorTests(unittest.TestCase):
    def test_missing_file_raises(self):
        # lobster-trace: cpptest_req.Parse_Config_File_Raises_When_File_Missing
        with self.assertRaises(FileNotFoundError):
            parse_config_file("/no/such/config.yaml")

    def test_invalid_yaml_raises(self):
        # lobster-trace: cpptest_req.Parse_Config_File_Raises_On_Invalid_YAML
        with TempContentFile("codebeamer_url: : bad\n") as file_name:
            with self.assertRaises(LOBSTER_Exception):
                parse_config_file(file_name)

    def test_missing_codebeamer_url_raises(self):
        # lobster-trace: cpptest_req.Parse_Config_File_Validates_Mandatory_And_Optional_Keys
        with TempContentFile("kind: req\n") as file_name:
            with self.assertRaises(KeyError):
                parse_config_file(file_name)

    def test_invalid_kind_value_raises(self):
        # lobster-trace: cpptest_req.Parse_Config_File_Validates_Mandatory_And_Optional_Keys
        with TempContentFile(
            'codebeamer_url: "https://codebeamer.com"\nkind: "bogus"\n'
        ) as file_name:
            with self.assertRaises(ValueError):
                parse_config_file(file_name)


class ConfigDefaultsTest(unittest.TestCase):
    def test_files_defaults_to_current_directory(self):
        # lobster-trace: cpptest_req.Config_Files_Defaults_To_Current_Directory
        config = Config(codebeamer_url="https://codebeamer.com")
        self.assertEqual(config.files, ["."])


class GetTestFileListExplicitExtensionTest(unittest.TestCase):
    def test_explicit_file_ignores_extension(self):
        # lobster-trace: cpptest_req.Get_Test_File_List_Explicit_File_Ignores_Extension
        with TempContentFile("// not a recognized extension\n") as file_name:
            result = get_test_file_list([file_name], [".cpp", ".cc", ".c", ".h"])
            self.assertEqual(result, [file_name])


if __name__ == '__main__':
    unittest.main()

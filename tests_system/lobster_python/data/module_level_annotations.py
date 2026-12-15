# Copyright (C) 2026 Example
#
# lobster-trace: req.before_first_statement
# lobster-exclude: whole module annotation

import os


def first_function():
    return os.name


# lobster-trace: req.between_functions
def second_function():
    return 1


# lobster-exclude: utility class
class Helper:
    def method(self):
        return 2

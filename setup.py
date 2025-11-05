#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Minimal setup.py for custom commands and dynamic version handling.
Most configuration has been moved to pyproject.toml.
"""

import os
import sys
from shutil import rmtree

from setuptools import Command, setup

# Package meta-data.
NAME = 'ccimport'

here = os.path.abspath(os.path.dirname(__file__))
cwd = os.path.dirname(os.path.abspath(__file__))

# Load version from version.txt
with open('version.txt', 'r') as f:
    version = f.read().strip()


def _convert_build_number(build_number):
    parts = build_number.split(".")
    if len(parts) == 2:
        return "{}{:03d}".format(int(parts[0]), int(parts[1]))
    elif len(parts) == 1:
        return build_number
    else:
        raise NotImplementedError


# Handle dev version suffix from environment variable
env_suffix = os.environ.get("CCIMPORT_VERSION_SUFFIX", "")
if env_suffix != "":
    version += ".dev{}".format(_convert_build_number(env_suffix))

# Write version to __version__.py
version_path = os.path.join(cwd, NAME, '__version__.py')
with open(version_path, 'w') as f:
    f.write("__version__ = '{}'\n".format(version))


class UploadCommand(Command):
    """Support setup.py upload."""

    description = 'Build and publish the package.'
    user_options = []

    @staticmethod
    def status(s):
        """Prints things in bold."""
        print('\033[1m{0}\033[0m'.format(s))

    def initialize_options(self):
        pass

    def finalize_options(self):
        pass

    def run(self):
        try:
            self.status('Removing previous builds...')
            rmtree(os.path.join(here, 'dist'))
        except OSError:
            pass

        self.status('Building Source and Wheel distribution...')
        os.system('{0} -m build'.format(sys.executable))

        self.status('Uploading the package to PyPI via Twine...')
        os.system('twine upload dist/*')

        self.status('Pushing git tags...')
        os.system('git tag v{0}'.format(version))
        os.system('git push --tags')

        sys.exit()


# Minimal setup call - most config is in pyproject.toml
setup(
    cmdclass={
        'upload': UploadCommand,
    },
)

from setuptools import setup

import sys

if sys.version_info < (2, 7):
    install_requires.append('unittest2')

setup(
    name='teamspotter',
    author='Claude Kauffmann',
    author_email='claude.kauffmann@gmail.com',
    version='1.0.0',
    description="An author-collaborator visualization tool",
    long_description="",
    packages=[
    ],
    install_requires=[
        'Django==1.7',
        'djangorestframework==2.4.3',
        'biopython==1.66',
        'networkx==1.10',
        'numpy==1.10.2',
    ],
    classifiers=[
        'Programming Language :: Python',
    ],
)

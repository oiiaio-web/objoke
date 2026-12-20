# -*- coding: utf-8 -*-
from setuptools import setup

setup(
    name='objoke',
    version='0.1.0',
    description='一个正经的玩笑库 | A serious joke library for programmers',
    long_description=open('README.md', encoding='utf-8').read(),
    long_description_content_type='text/markdown',
    author='oiiaio-web',
    author_email='3926580760@qq.com',
    url='https://github.com/oiiaio-web/objoke',
    license='Apache 2.0',
    packages=['objoke', 'objoke.experiments'],
    package_data={
        'objoke.experiments': ['manifest.json', 'data/*'],
    },
    include_package_data=True,
    install_requires=[
        'pygame-ce',
    ],
    python_requires='>=3.6',
    entry_points={
        'console_scripts': [
            'objoke=objoke.__main__:main',
        ],
    },
    classifiers=[
        'License :: OSI Approved :: Apache Software License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Topic :: Games/Entertainment',
    ],
)

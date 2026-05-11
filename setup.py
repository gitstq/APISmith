#!/usr/bin/env python3
"""
APISmith - Setup Script
"""

from setuptools import setup, find_packages
from pathlib import Path

# 读取README
readme_path = Path(__file__).parent / "README.md"
long_description = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""

setup(
    name="apismit",
    version="1.0.0",
    author="APISmith Team",
    author_email="apismit@example.com",
    description="🔧 APISmith - AI驱动的API设计与Mock一体化CLI工具",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/apismit",
    py_modules=["apismit"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Testing :: Mocking",
        "Topic :: Software Development :: Code Generators",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "apismit=apismit:main",
        ],
    },
    keywords="api mock server cli openapi swagger testing development",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/apismit/issues",
        "Source": "https://github.com/yourusername/apismit",
        "Documentation": "https://github.com/yourusername/apismit#readme",
    },
)

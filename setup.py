from setuptools import setup, find_packages

setup(
    name="autorun-dev",
    version="1.0.0",
    description="Automatically restart Python scripts when files change",
    packages=find_packages(),
    install_requires=["watchdog>=4.0.0"],
    entry_points={
    "console_scripts": [
        "autorun=autorun.cli:main",
        "autorun-setup=autorun.setup_env:main"
        ]
    },
    python_requires=">=3.9",
)

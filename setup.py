from pathlib import Path
from setuptools import find_packages, setup

BASE_DIR = Path(__file__).resolve().parent
README_PATH = BASE_DIR / "README.md"
long_description = (
    README_PATH.read_text(encoding="utf-8") if README_PATH.exists() else ""
)

setup(
    name="cool-game",
    version="0.1.0",
    description="Cool.game Python package",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="luisdiko14-lab",
    url="https://github.com/luisdiko14-lab/Cool.game",
    packages=find_packages(exclude=("tests*", "docs*")),
    include_package_data=True,
    python_requires=">=3.9",
    install_requires=[
        # Add runtime dependencies here, e.g.:
        # "pygame>=2.5.0",
    ],
    extras_require={
        "dev": [
            "pytest>=8.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            # Update module/function to match your main game entry point:
            # "cool-game=cool_game.main:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
)

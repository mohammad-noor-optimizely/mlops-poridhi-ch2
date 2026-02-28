from setuptools import find_packages, setup


setup(
    name="mlops_modular_project",
    version="0.1.0",
    author = "Your Name",
    description="A modular MLOps project structure",
    author_email="noor.raghib.12@gmail.com",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="your-github-repo",
    packages=find_packages(),
    classifiers = [
        "Development Status :: 3 - Beta",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.8',
    install_requires = open('requirements.txt').read().splitlines(),
    extras_require= {
        'dev': [
            'pytest',
            'pytest-cov',
            'ruff',
            'black',
            'isort',
            'mypy',
        ]
    }
)
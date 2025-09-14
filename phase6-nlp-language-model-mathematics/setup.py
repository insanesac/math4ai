from setuptools import setup, find_packages

setup(
    name="phase6-nlp-language-model-mathematics",
    version="1.0.0",
    description="Phase 6: NLP & Language Model Mathematics - Educational Notebooks",
    author="AI Tutorial Series",
    packages=find_packages(),
    install_requires=[
        "numpy>=1.21.0",
        "matplotlib>=3.5.0", 
        "jupyter>=1.0.0",
        "seaborn>=0.11.0",
        "pandas>=1.3.0",
        "scipy>=1.7.0",
        "scikit-learn>=1.0.0",
    ],
    python_requires=">=3.7",
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Education", 
        "Topic :: Scientific/Engineering :: Mathematics",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
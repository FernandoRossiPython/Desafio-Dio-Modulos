from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="desafio-dio-meu-pacote",   
    version="0.0.1",
    author="fernando rossi maiorchini",
    author_email="fernando.cgr.com",
    description="Um pacote de setuptools",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/fernandorossipython/desafio-dio-meu-pacote",
    packages=find_packages(exclude=("tests",)),
    python_requires=">=3.8",
    install_requires=[],  
    classifiers=[
        "Python :: 3",
        
    ],
)
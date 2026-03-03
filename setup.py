from setuptools import setup, find_packages

with open("requirements.txt") as f:
    install_requires = f.read().strip().split("\n")

setup(
    name="credit_card_reconciliation",
    version="1.0.0",
    description="Verarbeitung von Viseca-Kreditkartenabrechnungen: PDF-Extraktion via Azure OpenAI GPT-4o, Belegkontrolle & automatische Erinnerungen",
    author="Joker IT AG",
    author_email="info@jokerit.ch",
    packages=find_packages(),
    zip_safe=False,
    include_package_data=True,
    install_requires=install_requires,
    python_requires=">=3.12",
)

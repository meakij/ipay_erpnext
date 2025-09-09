from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in erpnextapp/__init__.py
from erpnextapp import __version__ as version

setup(
	name="erpnextapp",
	version="0.0.1",
	description="ERPNext App with iPay Payment Integration",
	author="Souley Meaki",
	author_email="souley.meaki@outlook.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)

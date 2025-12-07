from setuptools import setup, find_packages

setup(
    name="my_package",
    use_scm_version=True,  # dynamic from git tags
    setup_requires=["setuptools_scm"],
    packages=find_packages(),
)

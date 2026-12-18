from os.path import dirname, join, realpath
from setuptools import setup


__version__ = '1.4.0'


with open('README.md', encoding='utf-8') as f:
    readme = f.read()

with open(join(dirname(realpath(__file__)), 'requirements.txt')) as f:
    PACKAGE_INSTALL_REQUIRES = [line.strip() for line in f if line.strip()]

print(PACKAGE_INSTALL_REQUIRES)

setup(
    version=__version__,
    name='Salesforce-FuelSDK-Sans',
    description='Salesforce Marketing Cloud Fuel SDK for Python',
    long_description=readme,
    long_description_content_type="text/markdown",
    author='Seahawks8',
    py_modules=['ET_Client'],
    python_requires='>=3.10',
    packages=['FuelSDK'],
    url='https://github.com/seahawks8/FuelSDK-Python',
    project_urls={
        'Source': 'https://github.com/seahawks8/FuelSDK-Python',
        'Changelog': 'https://github.com/seahawks8/FuelSDK-Python/releases',
    },
    license='MIT',
    install_requires=PACKAGE_INSTALL_REQUIRES,
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Topic :: Software Development :: Libraries',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Programming Language :: Python :: 3.15',
    ],
)
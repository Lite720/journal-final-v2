import pybliometrics
from pybliometrics.scopus import ScopusSearch

print(f"Pyblio's config file {pybliometrics.scopus.utils.constants.CONFIG_FILE}")

pybliometrics.scopus.init(keys=['f69f979012deb0b38a0f7e6907ac66f2',''])

print(f"Pyblio's config file {pybliometrics.scopus.utils.constants.CONFIG_FILE}")

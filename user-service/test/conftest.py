import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
service_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

if project_root not in sys.path:
    sys.path.insert(0, project_root)
if service_root not in sys.path:
    sys.path.insert(0, service_root)

import pytest

@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"

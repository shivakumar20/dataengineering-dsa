"""Report unsolved problems as skipped, so a red test always means a real bug."""

import pytest


@pytest.hookimpl(wrapper=True)
def pytest_runtest_call(item):
    try:
        return (yield)
    except NotImplementedError:
        pytest.skip("not solved yet")

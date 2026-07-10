import pytest

from app.tasks.sample_retry_task import process_payment


def test_retry():

    with pytest.raises(Exception):
        process_payment()
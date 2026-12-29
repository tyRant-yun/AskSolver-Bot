"""Regression checks for buffered writes left behind by a dead worker."""

import errno
import subprocess
import sys
from unittest.mock import Mock

import pytest

from adapters.riverline_sixmax.client import Client


def test_close_flushes_pending_input_after_real_child_exit(tmp_path):
    client = Client(tmp_path)
    child = subprocess.Popen(
        [sys.executable, "-I", "-c", "pass"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, bufsize=8192,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    client.child = child
    try:
        child.wait(timeout=10)
        # Buffer the frame without flushing until close. No sleeping or exit race.
        child.stdin.write(b"pending\n")
        client.close()
        assert child.stdin.closed and child.stdout.closed
        assert client.child is None
        client.close()
    finally:
        if child.poll() is None:
            child.kill()
            child.wait(timeout=10)
        child.stdout.close()


@pytest.mark.parametrize("code", [errno.EPIPE, errno.EINVAL])
def test_close_continues_after_expected_stdin_error(tmp_path, code):
    client = Client(tmp_path)
    child = client.child = Mock()
    child.poll.return_value = 1
    child.stdin.close.side_effect = OSError(code, "flush")
    client.close()
    child.stdout.close.assert_called_once_with()


@pytest.mark.parametrize("stream, status, code", [
    ("stdin", None, errno.EPIPE),
    ("stdin", None, errno.EINVAL),
    ("stdin", 0, errno.EACCES),
    ("stdout", 0, errno.EPIPE),
    ("stdout", 0, errno.EINVAL),
])
def test_close_propagates_unexpected_errors(tmp_path, stream, status, code):
    client = Client(tmp_path)
    child = client.child = Mock()
    child.poll.return_value = status
    error = OSError(code, "close")
    getattr(child, stream).close.side_effect = error
    with pytest.raises(OSError) as raised:
        client.close()
    assert raised.value is error

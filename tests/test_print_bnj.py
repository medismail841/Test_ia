import io
import sys
from contextlib import redirect_stdout

from src.print_bnj import display_bnj


def test_display_bnj_outputs_bnj():
    buf = io.StringIO()
    with redirect_stdout(buf):
        display_bnj()
    output = buf.getvalue().strip()
    assert output == "bnj"

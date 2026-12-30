import hashlib, json, subprocess, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
import pytest
from echo_containment import FORENSIC_ANCHOR, isolate_echo, receipt

def test_contained_without_anchor():
    r = receipt("hello")
    assert r["contained"] is True and r["anchor_present"] is False
    assert r["input_sha256"] == hashlib.sha256(b"hello").hexdigest()

def test_anchor_passes_and_type_checked():
    text = f"x {FORENSIC_ANCHOR} y"
    assert isolate_echo(text) == text
    assert receipt(text)["contained"] is False
    with pytest.raises(TypeError):
        isolate_echo(b"bytes")

def test_cli_exit_codes():
    script = str(pathlib.Path(__file__).parent.parent / "echo_containment.py")
    p = subprocess.run([sys.executable, script], input="hello",
                       capture_output=True, text=True)
    assert p.returncode == 2
    assert json.loads(p.stdout)["contained"] is True
    p = subprocess.run([sys.executable, script], input=FORENSIC_ANCHOR,
                       capture_output=True, text=True)
    assert p.returncode == 0

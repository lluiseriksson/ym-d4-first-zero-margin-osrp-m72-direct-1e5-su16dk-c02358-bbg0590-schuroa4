import json
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERIFIER = ROOT / "python" / "verify_cycle24_exact.py"
LEAN_FILE = ROOT / "lean" / "Cycle24Certificates.lean"


def _run_verifier() -> dict:
    proc = subprocess.run(
        [sys.executable, "-W", "error", str(VERIFIER)],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(proc.stdout)


def test_1_verifier_all_8_certificates_pass():
    data = _run_verifier()
    assert data["cycle"] == 24
    assert data["all_passed"] is True
    assert len(data["certificates"]) == 8
    assert len(data["sha256_16"]) == 16


def test_2_strict_zero_float_ast_audit():
    data = _run_verifier()
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0, "ast_div": 0}


def test_3_trackA_first_zero_margin_osrp_and_direct_1e5():
    data = _run_verifier()
    c1 = data["certificates"][0]
    c2 = data["certificates"][1]
    c3 = data["certificates"][2]
    assert Fraction(c1["OSRP_gamma72_star_zero_margin"]) < 1
    assert Fraction(c2["OSRP_L14_m8_inf"]) < 1
    assert Fraction(c3["DIRECT_m4_SIG_2hop"]) > Fraction(1, 100000)
    assert Fraction(c3["DIRECT_m4_BAL_2hop"]) > Fraction(1, 100000)
    assert Fraction(c3["DIRECT_m3_gamma"]) < Fraction(8, 10)


def test_4_trackB_su16dk_c0_2358_bbg0590_and_3orb():
    data = _run_verifier()
    c4 = data["certificates"][3]
    c5 = data["certificates"][4]
    c6 = data["certificates"][5]
    assert Fraction(c4["SU16_HK_gamma"]) > Fraction(10132119, 100000000)
    assert Fraction(c5["AllN_C0_ge50"]) < Fraction(24, 10)
    assert Fraction(c5["AllN_C0_ge20"]) < Fraction(25, 10)
    assert Fraction(c6["SU3_Wilson_BBG_beta"]) == Fraction(59, 100)
    assert Fraction(c6["ThreeOrb_Z2L_SU3_V24"]) > Fraction(8687, 100000)


def test_5_trackC_schuroa4_sweep_and_L8_shootout():
    data = _run_verifier()
    c7 = data["certificates"][6]
    c8 = data["certificates"][7]
    assert Fraction(c7["SchurOa4_n2_C_lin"]) < 2
    assert Fraction(c8["SchurOa4_L8_gP2_interp_0401"]) < Fraction(2168, 1000)
    assert Fraction(c8["ThreeOrb_Z2L_L8_chi2dof"]) < 1


def test_6_lean_source_no_sorry_no_axioms_no_nested_comment():
    src = LEAN_FILE.read_text(encoding="utf-8")
    code_only = re.sub(r"/-.*?-/", "", src, flags=re.S)
    assert "sorry" not in code_only
    assert "axiom " not in code_only
    assert "+/-" not in src
    assert src.count("#print axioms ") == 5


def test_7_deterministic_sha256_hash():
    d1 = _run_verifier()
    d2 = _run_verifier()
    assert d1["sha256_16"] == d2["sha256_16"]

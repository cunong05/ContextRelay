"""Quality gate for the ContextRelay synthetic scenario."""

from demo import buggy_key, fixed_key, run_scenario


def test_buggy_key_double_charges():
    result = run_scenario(buggy_key)
    assert result["charges"] == 2
    assert result["quality_pass"] is False


def test_fixed_key_single_charge():
    result = run_scenario(fixed_key)
    assert result["charges"] == 1
    assert result["same_record"] is True
    assert result["quality_pass"] is True


if __name__ == "__main__":
    test_buggy_key_double_charges()
    test_fixed_key_single_charge()
    print("2/2 quality tests passed")

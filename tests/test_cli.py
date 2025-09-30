# tests/test_cli.py
import pytest
from calculator import cli

def test_to_number_valid():
    assert cli.to_number("3") == 3
    assert pytest.approx(cli.to_number("2.5")) == 2.5

def test_to_number_invalid():
    with pytest.raises(ValueError):
        cli.to_number("foo")

def test_parse_and_compute_add():
    result, exit_flag = cli.parse_and_compute("add 1 2")
    assert exit_flag is False
    assert result == 3.0

def test_parse_and_compute_unknown_operation():
    with pytest.raises(ValueError):
        cli.parse_and_compute("pow 2 3")

def test_parse_and_compute_bad_format():
    with pytest.raises(ValueError):
        cli.parse_and_compute("add 1")  # missing argument

def test_parse_and_compute_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        # parse_and_compute will call divide and raise
        cli.parse_and_compute("div 1 0")

def test_repl_flow(monkeypatch, capsys):
    # Simulate user pressing blank line, then add, then bad divide, then quit
    inputs = iter(["", "add 2 3", "div 4 0", "quit"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(inputs))
    # run the REPL (it will exit on 'quit')
    cli.main()
    captured = capsys.readouterr()
    # should show result and an error message for divide by zero
    assert "5.0" in captured.out  # add 2 3 -> 5.0 printed
    assert "Error: Cannot divide by zero" in captured.out or "Error: Cannot divide by zero" in captured.err

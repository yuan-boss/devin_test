"""Unit tests for hello.py."""

from hello import greet, parse_args, main


def test_greet_default():
    assert greet() == "Hello, World!"


def test_greet_custom_name():
    assert greet("Richard") == "Hello, Richard!"


def test_greet_custom_greeting():
    assert greet("Richard", "Hi") == "Hi, Richard!"


def test_parse_args_defaults():
    args = parse_args([])
    assert args.name == "World"
    assert args.greeting == "Hello"


def test_parse_args_custom():
    args = parse_args(["Alice", "--greeting", "Hey"])
    assert args.name == "Alice"
    assert args.greeting == "Hey"


def test_main_output(capsys):
    main(["Bob", "-g", "Hi"])
    captured = capsys.readouterr()
    assert captured.out.strip() == "Hi, Bob!"

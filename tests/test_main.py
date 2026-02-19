import pickle
import os
import pytest
from save_arguments import save_args_to_pickle


def test_saves_basic_args(tmp_path):
    output = tmp_path / "test.pkl"

    def my_func(a, b, c=10):
        save_args_to_pickle(str(output))

    my_func(1, 2, c=30)

    assert output.exists()
    with open(output, "rb") as f:
        data = pickle.load(f)

    assert data == {"a": 1, "b": 2, "c": 30}


def test_saves_varargs(tmp_path):
    output = tmp_path / "varargs.pkl"

    def my_func(a, *args):
        save_args_to_pickle(str(output))

    my_func(1, "x", "y")

    with open(output, "rb") as f:
        data = pickle.load(f)

    assert data["a"] == 1
    assert data["args"] == ("x", "y")


def test_saves_kwargs(tmp_path):
    output = tmp_path / "kwargs.pkl"

    def my_func(**kwargs):
        save_args_to_pickle(str(output))

    my_func(debug=True, mode="fast")

    with open(output, "rb") as f:
        data = pickle.load(f)

    assert data["kwargs"] == {"debug": True, "mode": "fast"}

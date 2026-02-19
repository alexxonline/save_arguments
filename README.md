# Save Arguments

A simple Python package to save function arguments to a pickle file — useful for debugging and caching inputs.

## Installation

```bash
pip install save-arguments
```

## Usage

```python
from save_arguments import save_args_to_pickle

def my_function(a, b, c=10, *extra_args, **extra_kwargs):
    save_args_to_pickle("my_function_state.pkl")
    return a + b + c

my_function(1, 2, 30, "hello", "world", debug=True)
```

## License

[MIT](LICENSE)

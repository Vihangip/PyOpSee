# PyOpSee

PyOpSee is a dynamic analysis tool for generating interactive, hierarchical coverage reports.

## Usage Instructions

We provide a basic demo project in the `/demo_project` directory.

Below are instructions for PyOpSee on this demo:

1. Ensure you are running Python 3.11 (or newer)
```sh
% python --version
Python 3.11.15
```
3. (optional) Set up a new virtual environment:
 ```sh
 % python -m venv .venv
 % source .venv/bin/activate
 ```
3.  Install PyTest:
```sh
% pip install pytest
```
4.  Run the `pyopsee` module on the demo project:
```sh
% cd PyOpSee
% python -m pyopsee ../demo_project/
```

# [VIDEO LINK](https://www.youtube.com/watch?v=fSvUX85TJ_8)
# PyOpSee

PyOpSee is a dynamic analysis tool for generating interactive, hierarchical coverage reports.

## Usage Instructions

We provide a basic demo project in the `/demo_project` directory.

Below are instructions for PyOpSee on this demo:

1. Ensure you are running Python 3.10 (or newer)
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
% pip install -r PyOpSee/requirements.txt
```
4.  Run the `pyopsee` module on the demo project:
```sh
% cd PyOpSee
% python -m pyopsee ../demo_project/
```
5. PyOpSee will run the tests in the demo project and open an interactive coverage report in your default browser. The location of the generated coverage report will also be printed to standard output.

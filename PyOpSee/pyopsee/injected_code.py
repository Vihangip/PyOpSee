# Example of what the injected code might look like

LOG_FILE_PATH = "defined earlier" # probably passed as a param
branch_id = 1                     # passed as param
import os
with open(LOG_FILE_PATH, 'a') as f:
    f.write(f"""${os.environ.get('PYTEST_CURRENT_TEST').split("::")[0]}, 
            ${os.environ.get('PYTEST_CURRENT_TEST').split("::")[-1].split(" (")[0]},
            ${branch_id}""")
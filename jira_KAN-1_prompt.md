# Implementation Task

## Objective
Create a minimal Python program that displays the string **“bnj”** on the screen, satisfying the Jira ticket KAN-1.

## Context
The repository currently contains no implementation for this feature. The project uses `pytest` for testing and follows a conventional `src/` directory layout.

## Requirements
- A Python module that prints the text “bnj” to standard output.
- A test that verifies the output.
- No additional functionality or dependencies.

## Implementation
1. **Create the module**  
   Add a new file `src/print_bnj.py` with the following content:
Create a Python script that prints "hello" to the console.

## Context
The goal is to implement a basic Python functionality as per ticket KAN-1 to ensure the environment can execute simple print statements.

## Requirements
- Create a Python file.
- Implement a `print` statement that outputs the string "hello".

## Implementation
1. Inspect the project structure to determine the appropriate location for the script.
2. Create a new Python file (e.g., `hello.py`).
3. Add the following code to the file:
   ```python
   def display_bnj() -> None:
       """Prints the string 'bnj' to stdout."""
       print("bnj")

   if __name__ == "__main__":
       display_bnj()
   ```

2. **Add a test**  
   Create a test file `tests/test_print_bnj.py`:
   ```python
   import io
   import sys
   from contextlib import redirect_stdout

   from src.print_bnj import display_bnj

   def test_display_bnj_outputs_bnj():
       buf = io.StringIO()
       with redirect_stdout(buf):
           display_bnj()
       output = buf.getvalue().strip()
       assert output == "bnj"
   ```

3. **Ensure test discovery**  
   If the project uses a `tests/` directory, no further changes are needed. If tests are located elsewhere, adjust the path accordingly.

4. **Run tests**  
   Execute `pytest` to confirm that the new test passes.

## Acceptance Criteria
- Running `python src/print_bnj.py` prints `bnj` to the console.
- `pytest` reports the new test as passing.
- No other parts of the project are affected.

## Validation
- Verify console output manually: `python src/print_bnj.py` → should display `bnj`.
- Run `pytest` and check that `test_display_bnj_outputs_bnj` passes.

## Final Report
Implemented a simple Python module `src/print_bnj.py` that prints “bnj” and added a corresponding `pytest` test to validate the output. No other files were modified.
4. Ensure the file is saved with the correct permissions.

## Acceptance Criteria
- [ ] A Python file is created.
- [ ] The code contains a print statement for "hello".
- [ ] Running the code outputs "hello" to the standard output.

## Validation
1. Execute the script using the command: `python hello.py`.
2. Verify that the console output is exactly `hello`.

## Final Report
- List the created file.
- Confirm the output of the execution.

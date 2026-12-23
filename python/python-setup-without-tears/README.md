# How to set up Python for data analysis without getting stuck

> Companion code for [How to set up Python for data analysis without getting stuck](https://analyticsmadesimple.com/tutorials/python-setup-without-tears/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)
- [`commands_3.sh`](./commands_3.sh)
- [`commands_4.sh`](./commands_4.sh)
- [`commands_5.sh`](./commands_5.sh)
- [`example.py`](./example.py)
- [`hello_orders.csv`](./hello_orders.csv) (practice data)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Mac (high level)

After the install finishes, open Terminal and run the commands below to check it:

```bash
python3 --version
pip3 --version
```

You want to see a version number and not the message “command not found.” If both commands work, you are ready to make a virtual environment.

## Windows (high level)

Then open PowerShell or Command Prompt and run this check:

```bash
python --version
pip --version
```

These two commands print the version of Python and of pip, the tool that installs Python add-ons. Seeing a 3.x number for both means Windows can find Python, which is what the checkbox above was for.

## Worked setup: venv, activate, pip, hello DataFrame

**Mac / Linux** (from inside your project folder):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install pandas
```

**Example:**

**Windows** (PowerShell), same idea:

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install pandas
```

When the venv is active, your prompt often shows `(.venv)`. That little prefix means packages will install here and not into the whole machine, and you can leave the bubble later by typing `deactivate`.

## Hello DataFrame

With the venv active, run a short script (or notebook cells with the same lines):

```python
import pandas as pd

orders = pd.read_csv("hello_orders.csv")

print(orders.head())
print(orders.shape)
print(orders.columns.tolist())
```

**Example output:**

## Jupyter without getting lost

Inside the active venv you can install Jupyter if you want the classic notebook UI (the screens and buttons people use):

```bash
python -m pip install jupyter
jupyter notebook
```

You can also use notebooks inside Visual Studio Code, which many analysts prefer because their files and version history live in one place. Either way, remember that notebooks can run cells out of order. Before you trust a result, choose “Restart kernel and run all,” which is ordinary professional hygiene and not pedantry.

---

Full explanation: [How to set up Python for data analysis without getting stuck](https://analyticsmadesimple.com/tutorials/python-setup-without-tears/)

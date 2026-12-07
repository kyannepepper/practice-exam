# Terminal commands

Run these inside the project folder (`cd` into it first).

## 1. Set up Python (once per project)

```bash
# Make a virtual environment: a private place for this project's packages
python3 -m venv venv

# Turn it on. The prompt should show (venv).
# Do this again every time I open a new terminal.
source venv/bin/activate

# Install the testing tools (this line also goes in the GitHub Actions file)
#   pytest          = runs the tests
#   pytest-describe = lets me group tests in describe_ functions
#   pytest-spec     = readable output with --spec
#   pytest-mock     = gives me mocker, for stubs and mocks
pip install pytest pytest-describe pytest-spec pytest-mock
```

## 2. Tell git what to skip

```bash
# Don't upload the venv folder (thousands of installed files)
# >> adds a line to the end of the file. One > would erase the file first!
echo "venv/" >> .gitignore

# Don't upload the junk files Python makes when it runs
echo "__pycache__/" >> .gitignore
```

## 3. Make a test file and run it

```bash
# Make an empty file (the name must start with test_)
touch test_battery.py

# Run all the tests. Check the "passed" number!
python -m pytest
```

## 4. Push to GitHub

```bash
# See what will be uploaded. venv/ and __pycache__/ should NOT be listed.
git status

# Choose the files, save them with a message, upload them
git add .
git commit -m "Describe what I changed"
git push
```

## Fixes

```bash
# ONLY if a clone points to someone else's repo.
# Check where it points first:
git remote -v
# Then point it to MY repo. This one is for the PRACTICE repo, so change
# practice-exam to the right repo name for anything else!
git remote set-url origin git@github.com:kyannepepper/practice-exam.git
```

```bash
# ONLY if __pycache__ already got pushed by accident.
echo "__pycache__/" >> .gitignore     # skip it from now on (if not already there)
git rm -r --cached __pycache__        # stop tracking it, but keep it on my computer
git add .gitignore
git commit -m "Ignore pycache"
git push
```

## Useful while testing

```bash
python -m pytest --spec                   # run everything, readable output
python -m pytest test_battery.py --spec   # run one file
python -m pytest -k empty                 # only tests with "empty" in the name
                                          # ("deselected" = not run, not failed)
git diff battery.py                       # see what I changed (q to quit)
git restore battery.py                    # throw away my uncommitted changes to this file!
```

## What errors mean

| What I see | What to check |
|---|---|
| Fewer tests than I wrote | Indentation, or two tests with the same name |
| `IndentationError` | Go to that line number. Does it line up with its neighbors? One bad space stops the whole file. |
| `has no attribute 'charge'` | Wrong name. Look at the class for the right one. |
| `assert False == True` | Left = what I got, right = what I expected |
| The test acts like my setup never happened | Misspelled variable. Compare it with `__init__`. |
| `Expected ... to be called once. Called 0 times.` | The code never called the fake |
| `fixture 'mocker' not found` | pytest-mock isn't installed, or the venv is off |
| `No module named pytest` | Turn on the venv: `source venv/bin/activate` |
| Weird error from the app's code, not my test | Leftover or bad file? Check the cleanup above `yield`. |
| GitHub asks for a username | Use the SSH address: `git@github.com:...` |

## How to pick tests for a method

1. What makes it **work**? Pick numbers that land in the middle.
2. What makes it **fail**? Write one test per reason, so nothing else can cause the failure.
3. Where are the **edges**? Zero, negative, empty, full, exactly at the limit.
4. Check the **return value** and **what changed**.

## Before I say I'm done

- [ ] All tests pass on my laptop, and the number is right
- [ ] `git status` shows nothing left to push
- [ ] Two green checks in the Actions tab
- [ ] I opened each job and saw the right "passed" number

# ConeFlow Desktop
Open this folder in VS Code on macOS. Use Python 3.12 or 3.14 with Tk.
Run each command in Terminal.
```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```
Change cones per carton to 24. Carton count scales cost and time linearly, with no downtime. Animation shows one carton. Run tests with python -m unittest -v.

The random forest fits synthetic cycle times on startup. Rules filter full-layer recipes and rank predictions by time or cost. Both goals may select the same recipe. Test cycles reuse known configurations. All capacities, timing and prices are fictional. No hardware interface, physical safety validation, actual quality inspection or real profitability estimates.

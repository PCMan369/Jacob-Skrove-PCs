#!/usr/bin/env python3
"""Adds each sale's "Dollars off each part box" to js/data/events.js.

Runs right after content.py, which writes that file. Empty means $1; 0 means none.
"""
import json
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "js" / "data" / "events.js"

js = OUT.read_text(encoding="utf-8")
for sale in json.loads((ROOT / "content" / "events.json").read_text(encoding="utf-8"))["events"]:
    amount = sale.get("boxDiscount")
    if amount in (None, ""):
        amount = 1
    if isinstance(amount, bool) or not isinstance(amount, (int, float)) or not math.isfinite(amount) or amount < 0:
        sys.exit('Sale "{}": dollars off each part box must be a number, like 1.'.format(sale.get("name")))
    marker = "    id: {},\n".format(json.dumps(str(sale.get("id", "")).strip()))
    js = js.replace(marker, marker + "    boxDiscount: {},\n".format(json.dumps(amount)))
OUT.write_text(js, encoding="utf-8")

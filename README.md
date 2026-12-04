# vpn-user-license-tracker

Track VPN licence use against purchased licences per group from a CSV: OVER, NEAR LIMIT (90%+) or OK, worst first.

Sample input is included (sample-licenses.csv).

## How to run

```sh
python3 main.py sample-licenses.csv
```

## Example output

```
VPN licence use: 5 groups
IT Support: 52 of 50 licences used (104%) - OVER
Network: 28 of 30 licences used (93%) - NEAR LIMIT
Finance: 23 of 25 licences used (92%) - NEAR LIMIT
Sales: 36 of 40 licences used (90%) - NEAR LIMIT
HR: 12 of 20 licences used (60%) - OK
1 over, 3 near limit, 1 OK.
```

Standard library only. Run the tests with `python3 -m unittest discover`.

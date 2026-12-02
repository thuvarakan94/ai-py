# ai-py

An AI engineering practice log with Python projects.

## Daily log

| Day | Date | What I built |
| --- | --- | --- |
| [1](day-01/) | 2026-12-02 | Built a [typed Python CLI](day-01/weather.py) that fetches current weather from Open-Meteo, validates the JSON response, and converts it into dataclasses. Added error handling for invalid coordinates, timeouts, HTTP failures, and malformed responses. Solved and tested [five Easy LeetCode problems](#day-1-leetcode-solutions) in Python. |

Put each day's files in a numbered folder. Day 1 is in `day-01/`. Use `day-02/` for Day 2 and continue in order. Add a log row after each day.

## Run the weather script

Use Python 3.10 or later. The script uses the standard library and the public [Open-Meteo Forecast API](https://open-meteo.com/en/docs).

```sh
python3 day-01/weather.py 6.9271 79.8612
```

Pass latitude followed by longitude. The script prints the forecast grid location, timestamp in UTC, temperature in °C, and wind speed in km/h. Errors go to stderr. The script exits with status 2 for invalid arguments and status 1 for request or response failures.

## Day 1 LeetCode solutions

| Problem | Technique | Time | Extra space |
| --- | --- | --- | --- |
| [1. Two Sum](day-01/p0001_two_sum.py) | Hash map | O(n) | O(n) |
| [20. Valid Parentheses](day-01/p0020_valid_parentheses.py) | Stack | O(n) | O(n) |
| [121. Best Time to Buy and Sell Stock](day-01/p0121_best_time_to_buy_and_sell_stock.py) | Running minimum | O(n) | O(1) |
| [242. Valid Anagram](day-01/p0242_valid_anagram.py) | Character counts | O(n + m) | O(1) for lowercase English letters |
| [704. Binary Search](day-01/p0704_binary_search.py) | Iterative binary search | O(log n) | O(1) |

The five solutions passed 14,313 local test cases.

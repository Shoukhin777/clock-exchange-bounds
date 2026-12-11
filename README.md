# Clock Exchange Bounds

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Estimate feasible clock-offset intervals from four-timestamp exchanges without adjusting system clocks.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Four integer timestamps per recorded exchange |
| Output | Round-trip delay, offset intervals and consistency result |
| Limits | Assumes shared units, constant offset and nonnegative delays; no live synchronization. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py exchange.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#ClockSynchronization #DistributedSystems #NetworkLatency #Diagnostics #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Estimate feasible clock-offset intervals from offline four-timestamp exchanges using exact integer arithmetic. No network traffic or clock adjustments are performed.

## Usage

Python 3.10+; standard library only. Save a synthetic input as exchange.json:

```json
{"samples":[{"t1":0,"t2":15,"t3":18,"t4":13},{"t1":20,"t2":32,"t3":34,"t4":25}]}
```

Run `python tool.py exchange.json` and `python -m unittest -v`.

t1 and t4 are send and receive timestamps on clock A; t2 and t3 are receive and send timestamps on clock B. All timestamps use the same integer unit and nominal rate. If clock B is offset from A by theta, and one-way delays are nonnegative, theta lies between t3-t4 and t2-t1. Network round-trip delay excludes the measured server processing duration. The midpoint is an estimate, not proof of symmetric delays. Exact rational values are encoded as numerator/denominator objects. The intersection assumes one constant offset across all exchanges; a null intersection indicates inconsistency with that model, not a diagnosed cause. Clock drift, hardware timestamp accuracy, clock steps, time authentication and real-time synchronization are outside scope. Use synthetic timestamps in public examples.

MIT License. See LICENSE.

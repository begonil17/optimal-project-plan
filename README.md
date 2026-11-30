# Optimal Project Plan Constructor

A personal project planner that uses dynamic programming with memoization to select the combination of projects with the highest total value within your available time.

Originally inspired by my knitting queue, getting excited about several projects, starting too many at once or struggling to decide which one to start.

## How it works

For each project, you enter:

- **Name**
- **Estimated time to complete**, in hours
- **Usefulness**, rated from 1 to 5
- **Interest**, rated from 1 to 5

The program calculates each project's value:

```text
value = interest × interest_coeff + usefulness × usefulness_coeff
```

It then selects a set of projects that maximizes total value without exceeding your available time. Each project can be selected at most once.

The result is a combination of projects to work on. It does not determine their order or assign calendar slots yet.

## Algorithm

The problem is modeled as **0/1 knapsack**:

| Knapsack concept | Project planner |
|---|---|
| Item | Project |
| Weight | Estimated completion time |
| Value | Weighted usefulness and interest |
| Capacity | Available time |

A recursive solver uses memoization to store computed results in a two-dimensional table. A reconstruction step retrieves the selected projects.

Time is represented in half-hour units. Available time is rounded down to the nearest half-hour and project durations are rounded up to keep the selected combination within the entered time budget.

## Requirements

- Python 3

## Getting started

Keep these files in the same directory:

```text
main.py
dp.py
config.json
```

Run the program:

```bash
python3 main.py
```

Enter your available time and project details when prompted.

## Configuration

Edit `config.json` to adjust how much each factor contributes to project value:

```json
{
    "interest_coeff": 5,
    "usefulness_coeff": 3
}
```

A higher coefficient gives that factor more influence.

Restart the program after changing the configuration.

## Example

With **2.5 hours** available and the default coefficients:

| Project | Time (hours) | Usefulness | Interest | Value |
|---|---:|---:|---:|---:|
| Scarf | 1 | 1 | 1 | 8 |
| Hat | 2 | 5 | 5 | 40 |
| Headband | 0.5 | 5 | 5 | 40 |

The program selects the **hat and headband**, using 2.5 hours for a total value of 80.

Currently, the output displays the selected project dictionaries. Their stored `time` values represent half-hour units.

## Future work

- Format the output into a readable project plan.
- Support custom value factors alongside usefulness and interest.
- Add a database to save projects and track their status.
- Allow users to update existing projects and generate new plans based on their remaining work.
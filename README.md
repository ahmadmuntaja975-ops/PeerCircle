# PeerCircle

Generate round-robin peer review pairs with byes for odd class sizes.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Use at least two unique participant names. Every pair meets exactly once.

## Example input

```json
{
  "students": [
    "A",
    "B",
    "C",
    "D",
    "E"
  ]
}
```

## Example result

```json
[
  {
    "pairs": [
      [
        "B",
        "E"
      ],
      [
        "C",
        "D"
      ]
    ],
    "bye": "A"
  },
  {
    "pairs": [
      [
        "A",
        "E"
      ],
      [
        "B",
        "C"
      ]
    ],
    "bye": "D"
  },
  {
    "pairs": [
      [
        "A",
        "D"
      ],
      [
        "E",
        "C"
      ]
    ],
    "bye": "B"
  },
  {
    "pairs": [
      [
        "A",
        "C"
      ],
      [
        "D",
        "B"
      ]
    ],
    "bye": "E"
  },
  {
    "pairs": [
      [
        "A",
        "B"
      ],
      [
        "D",
        "E"
      ]
    ],
    "bye": "C"
  }
]
```

## Reference check

The built-in test evaluates `len(output) == 5 and len({tuple(sorted(p)) for r in output for p in r["pairs"]}) == 10` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.

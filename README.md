# RFP Compliance Matrix

Extract numbered must/shall clauses into a human-reviewed requirement checklist.

## Quick start

Python 3.10+; no third-party runtime dependencies. From this directory:

```sh
python app.py
python -m unittest discover -v
```

The optional positional argument is a JSON file matching `example.json`. Output is JSON on stdout.

## Scope & limitations

Line-level heuristic; not legal advice or a complete RFP parser.

## Sample input

```json
{
  "text": "1. Vendor must hold insurance.\n2. Supplier shall not disclose records.\n3. Optional webinar."
}
```

## License

MIT. See LICENSE.


## Project ownership

Govind Singh Kushwah — GOVIND AI LABS. Early-stage independent reference implementation; AI-assisted development.

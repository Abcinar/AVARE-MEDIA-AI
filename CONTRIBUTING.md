# Contributing

AVARE MEDIA AI is in early development. Contributions are welcome through issues and reviewed pull requests.

## Before contributing

1. Open an issue for substantial changes so the architecture can be discussed first.
2. Do not include API keys, passwords, OAuth tokens, private keys, customer data, or production configuration.
3. Do not submit copied code or assets unless their license and redistribution rights are clear.
4. Keep module boundaries explicit: OIP, Social Media Agent, and Automation own separate domain responsibilities.
5. Do not represent planned, manual, heuristic, or demo behavior as a live integration.

## Development

- Python 3.11 or newer
- The shared core currently uses only the Python standard library.

Run the unit tests:

```bash
python -m unittest discover -s tests -v
```

## Pull requests

- Explain the problem and proposed behavior.
- Add or update tests for behavior changes.
- Keep changes focused and document compatibility implications.
- All contributions to software in this repository are offered under the repository's GNU AGPL-3.0-only license, subject to the terms in LICENSE.

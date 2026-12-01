# MergeMap

**A micro‑service that visualizes Git merge graphs as interactive SVGs, helping teams understand branch strategies.**

Understanding complex Git branch strategies can be a nightmare, especially when merge histories become tangled.
Teams often waste time deciphering who merged what and when, leading to mis‑communication and bugs.
Existing tools either produce static images or require manual diagramming, which is error‑prone and hard to keep up‑to‑date.

## Example



## Install

```bash
pip install -e ".[dev]"
```

## Usage

<!-- The 2-4 commands people actually need, one line each. -->

## How it works

<!-- 3-6 bullets: what it checks, computes or produces. -->

## Limitations

It does not scale well to extremely large repositories (hundreds of thousands of commits) and cannot visualize binary merges that lack textual history.

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).

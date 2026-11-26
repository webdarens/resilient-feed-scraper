# resilient-feed-scraper

Async feed ingestion primitives with proxy health circuit-breaking and cross-source content deduplication.

## Modules

- `proxy_pool.py` — latency-weighted proxy node pool with exponential cooldown backoff.
- `dedup.py` — URL/@mention-invariant SHA-256 content fingerprinting for multi-source repost filtering.
- `extract.py` — deterministic HTML unescaping and whitespace normalization.

## Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

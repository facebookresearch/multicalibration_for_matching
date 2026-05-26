# Multicalibration Yields Better Matchings

Code accompanying the paper *Weighted Multicalibration Yields Better Matchings*
(ICML 2026 submission).

## Quickstart

We recommend using [`uv`](https://docs.astral.sh/uv/getting-started/installation/)
for managing the Python environment and dependencies.

```bash
# Run an experiment from a registered config
uv run main.py --cfg sweep/top_k
uv run main.py --cfg sweep/complete_graph

# Rerun even if results already exist
uv run main.py --cfg sweep/top_k --redo

# Run from a config file path
uv run main.py --cfg path/to/config.py
```

Configs live under `wmcal/configs/`. Registry keys (e.g. `sweep/top_k`) are
resolved via `wmcal.configs.CONFIG_REGISTRY`; any `.py` file with an
`experiments` list and optional `WORKERS` value can also be passed directly.

## License

This project is MIT-licensed. See [LICENSE](LICENSE).

## Citation

If you use this code in your research, please cite our paper (forthcoming, ICML
2026). A BibTeX entry will be added here once the camera-ready version is
published.

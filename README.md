# Multicalibration Yields Better Matchings

Repository to host our code for running the experiments.


## Quickstart

We reommend using `uv` for managing the python environment and dependencies. You can find detailed instructions on how to install [here](example.com)


```bash
# To run individual experiments
uv run main.py --cfg sweep/top_k
uv run main.py --cfg sweep/complete_grapth

# To run a sweep of experiments
uv run main.py --cfg sweep/top_k
uv run main.py --cfg sweep/complete_grapth
```
# dsc-capstone
A study exploring the relative value of prediction of the effect on water depletion from the rise of data centers

## Data setup

`data/` is not tracked by git. After cloning, run this from the repo root (Python 3.8+, no packages needed):

```bash
python3 scripts/get_data.py     # on Windows: py scripts/get_data.py
```

It downloads about 264 MB, uses about 700 MB of disk once finished (about 1 GB while running), and verifies every file.
It is safe to rerun and only gets what is missing.

| Dataset | Where the script gets it |
|---|---|
| WRI Aqueduct 4.0 | Downloaded from [WRI](https://www.wri.org/) |
| USGS county water use, 2015 | Downloaded from [USGS ScienceBase](https://www.sciencebase.gov/catalog/item/get/5af3311be4b0da30c1b245d8) |
| IM3 data center atlas and siting projections | Unpacked from [`data_bundled/`](data_bundled/README.md) |

Use `--check` to verify without changing anything, or `--force` to replace files that differ from the team's copy.

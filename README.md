# DMR_benchmark_cyberDMR_data_module

Running simulation script:
```bash
python simulated_data.py
```
Automatically saves results in `/out` directory. 

Afterwards, results need to be merged using the `merge_simulated_samples.sh` script, which takes input dir and format of output file as argument:


```bash
bash merge_simulated_samples.sh <input_dir> <format>
```
Where `format` can be: `cyberDMR | HOME | Metilene | BSmooth | DSS"`
If format is not specified, the script saves in all formats.

## Omnibenchmark
`run_simulator.py` is the Omnibenchmark entry point. It runs the simulator and formatting scripts and saves the results in `./out/result`. It then combines the per-sample files in `formatted_Metilene` into `merged_metilene_results.tsv`, matching rows by chromosome and start position. 

The results directory is packaged as a `.tar.gz` archive at the path specified by `--output`. 

The archived `results` directory contains the sorted sample data and one `formatted_<format>` directory for each output format generated:

```text
results/
├── sorted_<sample>.tsv
├── formatted_<format>/
│   └── noh_sorted_<sample>.tsv
└── formatted_Metilene/
    ├── noh_sorted_<sample>.tsv
    └── merged_metilene_results.tsv
```

Each `noh_sorted_<sample>.tsv` is a headerless, tool-specific version of one sample. The combined Metilene file contains methylation values for all samples, aligned by chromosome and start position.

## Debugging script
Removes current ./out directory, runs simulation and saves output to cyberdmr.tar.gz
```bash
# run
rm -rf ./out && python run_simulator.py --output_dir ./out --name cyberDMR_sim --output data=out/cyberdmr.tar.gz

# check tar archive
tar -tzf cyberdmr.tar.gz
```

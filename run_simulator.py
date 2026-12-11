import argparse
import os
import subprocess
import pandas as pd
import tarfile

argument_parser = argparse.ArgumentParser(description="Run simulation script")
argument_parser.add_argument("--output_dir")
argument_parser.add_argument("--name")
argument_parser.add_argument("--output")

args = argument_parser.parse_args()
output_filename = args.output.split("data=")[1]

# run simulator
cmd = ["python", "simulated_data.py"]
subprocess.run(cmd)

# run merge script
cmd = ["bash", "merge_simulated_samples.sh", "out"]
subprocess.run(cmd)

# gather results in output file
tools = ["cyberDMR", "HOME", "Metilene", "MethyLasso"]
results_dir = "./out/result"

# combine results of metilene to one file
metilene_results = os.listdir(f"{results_dir}/formatted_Metilene")
metilene_out = pd.DataFrame()
for file in metilene_results:
    sample_name = file.removeprefix("noh_sorted_").removesuffix(".tsv")
    df = pd.read_csv(f"{results_dir}/formatted_Metilene/{file}", sep="\t", header=None)
    df = df.iloc[:, [0, 1, 3]]
    df.columns = ["chr", "start", sample_name]
    # merge with metilene_out on chr and start
    if metilene_out.empty:
        metilene_out = df
    else:
        metilene_out = pd.merge(metilene_out, df, on=["chr", "start"], how="outer")

metilene_out.to_csv(f"{results_dir}/formatted_Metilene/metilene.tsv", sep="\t", index=False)

# rename results dir: formatted_Metilene -> metilene
dirs_to_rename = os.listdir(f"{results_dir}")
for dir in dirs_to_rename:
    if dir.startswith("formatted_"):
        new_name = dir.removeprefix("formatted_").lower()
        os.rename(f"{results_dir}/{dir}", f"{results_dir}/{new_name}")

# add ground truth to results
ground_truth_path = f"./out/DMRs.txt"
subprocess.call(["cp", ground_truth_path, f"{results_dir}/ground_truth.txt"])

# zip up results to tar ball
with tarfile.open(f"{output_filename}", "w:gz") as tar:
    tar.add(f"{results_dir}", arcname="results")
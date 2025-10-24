import mlflow
import os

# --- FIX STARTS HERE ---
# set the tracking URI to a plain local path (no mlflow-artifacts)
tracking_dir = r"C:\Users\NITHIN\OneDrive\MLOps by Vikas\Day 6 ML Flow Experiment Tracking\MLOps-Experiment-with-MLFlow\mlruns"
mlflow.set_tracking_uri("file://" + tracking_dir.replace("\\", "/"))

# set experiment name
mlflow.set_experiment("local_experiment")
# --- FIX ENDS HERE ---

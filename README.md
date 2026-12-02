# Code and results for: Edge IoT Frameworks for Polymer Sensors: Physics-Informed Simulation, Drift-Aware TinyML and Communication Trade-Offs for Conducting-Polymer Chemiresistor Arrays

Authors: Abhishek Kumar, Chetna Shukla, Md Daniyal, Shruti Aggarwal, Syed Anas Ansar

Zenodo DOI: [10.5281/zenodo.24758263](https://doi.org/10.5281/zenodo.24758263)

## How to run
1. Open the notebook in Google Colab.
2. Choose **Runtime > Run all**.

The notebook is divided into numbered sections and prints its progress. It saves its results after every section, so a run can be paused and resumed where it stopped.

## Data
The main experiments use the physics-informed sensor-array simulator in the notebook and need no outside data.

The drift study also uses public data. The notebook downloads the *Gas Sensor Array Drift Dataset at Different Concentrations* (UCI Machine Learning Repository, dataset 270:
https://archive.ics.uci.edu/dataset/270/gas+sensor+array+drift+dataset+at+different+concentrations) automatically.
The dataset is **not** stored in this repository. Please follow the terms on the UCI page and cite:

* Vergara, A., Vembu, S., Ayhan, T., Ryan, M. A., Homer, M. L., & Huerta, R. (2012). Chemical gas sensor drift compensation using classifier ensembles. *Sensors and Actuators B: Chemical*, 166-167, 320-329.
* Rodriguez-Lujan, I., Fonollosa, J., Vergara, A., Homer, M., & Huerta, R. (2014). On the calibration of sensor arrays for pattern recognition using the minimal number of experiments. *Chemometrics and Intelligent Laboratory Systems*, 130, 123-134.

## Contents
* `Paper2_Edge_IoT_Polymer_Sensors_Colab.ipynb`: the Colab notebook (simulator, edge models, drift study, TinyML, LoRaWAN, health check and figures).
* `results/`: result tables (CSV), `results.json` and the figures used in the paper (`results/figures/`, PDF and PNG).
* figures/make_fig1.py regenerates Figure 1 of the paper (python make_fig1.py)
* `requirements.txt`: Python packages imported by the code (Colab already provides most of them).

## Licence
Code: MIT (see `LICENSE`). Results, tables and figures: CC BY 4.0.

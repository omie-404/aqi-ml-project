# AQI Prediction using FF-NN, CF-NN and LR-NN

End-term project for Machine Learning (5th semester).
Replication of: Ahmad & Ahmad (2023), "AQI prediction using layer recurrent
neural network model: a new approach", Environmental Monitoring and Assessment,
195:1180. https://doi.org/10.1007/s10661-023-11646-3

## Team
| Name | Role |
|------|------|
| (Person 1) | Data collection, cleaning, AQI calculation, exploration |
| (Person 2) | FF-NN from scratch, training and tuning |
| (Person 3) | CF-NN and LR-NN |
| (Person 4) | Metrics, seasonal analysis, comparison, MOC, repo setup |

## Goal
Predict daily AQI for Okhla Phase II, Delhi using three neural networks built
from scratch (NumPy) and compare them with the paper's results.

## Map of Content (MOC)
| Step | Notebook | What it does | Output |
|------|----------|--------------|--------|
| 1. Data and cleaning | 01_preprocessing.ipynb | Hourly to daily, handle missing values | data/processed/ |
| 2. AQI calculation | 01_preprocessing.ipynb | CPCB formula, Table 3 | AQI column |
| 3. FF-NN (17-25-1) | 02_ffnn_scratch.ipynb | Feed-forward network from scratch | results/ |
| 4. CF-NN and LR-NN | 03_cfnn_lrnn.ipynb | Cascade and recurrent networks | results/ |
| 5. Evaluation | 04_evaluation.ipynb | 12 metrics, plots, comparison with paper | figures/ |

## How to run
Run the notebooks in order (01, then 02 and 03, then 04).

## Rules
- One owner per notebook. Pull before you start, push when you finish.
- Do not rename files or columns without telling the group.

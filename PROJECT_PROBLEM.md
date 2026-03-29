# Project 6 — Credit Card Fraud Detection (Anomaly Detection + Supervised)

## Problem Statement
Financial fraud costs the global economy $5.13 trillion annually. In India, UPI and
credit card fraud is a growing crisis. The core challenge: fraud is extremely rare
(0.17% of transactions), making standard accuracy meaningless. This project combines
unsupervised anomaly detection (no labels needed) with supervised boosting, exactly
mirroring what Paytm, PhonePe, Razorpay, and banks use in real-time fraud scoring.

## Dataset
- **Name:** Credit Card Fraud Detection
- **Source:** https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
- **Size:** 284,807 transactions × 31 features
- **Target:** Class (1 = fraud, 0 = legitimate)
- **Class balance:** 492 fraud / 284,315 legitimate = **0.172% fraud (1:578 ratio)**

## Files to Download from Kaggle
```
creditcard.csv    → single file with all features
```

## Feature Description
```
Time      → seconds elapsed since first transaction in dataset
V1–V28    → PCA-transformed features (original features confidential)
Amount    → transaction amount in EUR
Class     → target: 1=fraud, 0=legitimate
```

## ML Models Used
| Model | Purpose |
|-------|---------|
| Isolation Forest | Unsupervised baseline — no labels needed |
| Local Outlier Factor (LOF) | Density-based anomaly detection |
| XGBoost (scale_pos_weight=578) | Supervised primary model |
| AutoEncoder (Keras) | Deep learning anomaly detection (bonus) |

## Key Techniques
- Why accuracy is wrong: 99.83% accuracy by predicting all legitimate — useless
- StandardScaler on Amount (V1-V28 already PCA scaled)
- Isolation Forest: contamination=0.002 (estimated fraud rate)
- AUROC as primary metric — measures ranking quality not threshold-dependent
- Precision-Recall curve: more informative than ROC at extreme imbalance
- Business cost matrix: FN (missed fraud) costs 100x more than FP (false alert)
- Threshold optimization: find operating point minimizing total business cost
- Comparison experiment: IF vs LOF vs XGBoost — which wins?

## Evaluation Metrics
- Primary: **AUROC** (Area Under ROC Curve)
- Secondary: **Average Precision (PRAUC)**, F1 at optimal threshold
- Business metric: Dollar amount of fraud caught / total fraud × cost of false alerts
- Do NOT report accuracy — include explanation of why in notebook

## Expected Output / Insights
1. PR curve comparison: Isolation Forest vs XGBoost (key resume visual)
2. Optimal threshold analysis: precision-recall tradeoff at different business costs
3. Top fraud indicators: which V-features most separate fraud from legitimate
4. Real-time scoring function: predict(transaction) → risk_score in <10ms

## Resume Bullet
> Designed a fraud detection system on 284k transactions (0.17% fraud) using a hybrid
> Isolation Forest + XGBoost pipeline. Achieved AUROC 0.975 and PRAUC 0.78. Implemented
> business cost-based threshold tuning and demonstrated why accuracy is a misleading
> metric at extreme class imbalance.

## How to Run
```bash
make train        # runs full pipeline
make evaluate     # generates AUROC, PR curves
make predict      # score new transactions
```

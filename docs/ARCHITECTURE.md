# Proposed architecture

Public or synthetic data → provenance/integrity gate → deterministic financial calculations and forensic analytics → calibrated risk estimates → source-linked regulatory rules → auditable findings and human review.

Financial modules: valuation, interest, discounting, statistics, accounting ratios, bonds, options, portfolio optimisation and performance. Forensics: transaction anomalies, graph relationships, financial statement anomalies, market abuse indicators, AML/CFT/CPF. Evaluate Random Forest, Isolation Forest, HMM (only with genuine temporal sequences), Bayesian networks (causal claims require justification), graph analytics, calibration and explainability against simple baselines.

Tools to audit: NumPy, SciPy, pandas, QuantLib, PyPortfolioOpt, statsmodels, scikit-learn, hmmlearn, pgmpy, NetworkX, OPA/Rego, Z3, RuleScan, OSCAL, MAPIE, SHAP, Streamlit, pytest. Do not install indiscriminately.

Candidate data: IBM AML synthetic, PaySim, Elliptic, SEC EDGAR, Bank of England, ONS, FRED, public Guernsey statistics. Audit licence, provenance, schema, temporal integrity, duplicates, leakage and class imbalance. No private data.

First demonstrator: synthetic investment firm; calculate risk indicators, flag anomalies, assess uncertainty, evaluate selected obligations and report evidence gaps. No automatic findings of criminal liability.

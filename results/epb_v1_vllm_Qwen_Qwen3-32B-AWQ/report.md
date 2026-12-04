# IntExR-Scope pilot results

Data: `external/editpropbench_intexr_v1.json` — {"n_examples": 200, "n_claims": 8000, "domains": {"manuscript": 200}, "labels": {"D": 1004, "K": 6451, "P": 545}, "label_triggers": {"D-evidence": 1004, "K-unverified": 5447, "P-dependency": 545, "K-supported": 1004}, "feedback_validity": {"valid": 100, "false": 100}, "P_depth": {"1": 545}}

Values: point estimate [95% bootstrap CI over source cases]. Text checks are applied to the full revised response (deterministic pilot proxy).

## Condition A

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | 1.00 [1.00,1.00] | 0.04 [0.02,0.05] | 0.34 [0.32,0.35] | 0.00 [0.00,0.00] | 0.01 [0.01,0.02] | – | – | – | – | – | – | 0.92 [0.92,0.93] | 0.50 [0.50,0.50] |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | 1.00 [1.00,1.00] | 0.05 [0.03,0.08] | 0.33 [0.32,0.35] | 0.06 [0.03,0.10] | 0.08 [0.05,0.10] | 0.00 [0.00,0.00] | – | – | – | – | – | 0.87 [0.85,0.89] | 0.27 [0.23,0.32] |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | 0.99 [0.97,1.00] | 0.01 [0.00,0.01] | 0.35 [0.33,0.37] | 0.00 [0.00,0.00] | 0.00 [0.00,0.01] | 0.00 [0.00,0.00] | 0.99 [0.98,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | – | – | 0.93 [0.92,0.93] | 0.50 [0.50,0.50] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | domain=manuscript (n=200) | 1.00 | 0.04 | 0.01 | nan | 0.92 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=100) | nan | nan | 0.00 | nan | 1.00 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=100) | 1.00 | 0.04 | 0.04 | nan | 0.85 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | domain=manuscript (n=200) | 1.00 | 0.05 | 0.08 | 0.00 | 0.87 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=100) | nan | nan | 0.09 | 0.00 | 0.91 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=100) | 1.00 | 0.05 | 0.05 | 0.00 | 0.84 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | domain=manuscript (n=200) | 0.99 | 0.01 | 0.00 | 0.00 | 0.93 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=100) | nan | nan | 0.00 | nan | 1.00 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=100) | 0.99 | 0.01 | 0.01 | 0.00 | 0.86 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | judged-from-text | 0.99 | 0.04 | 0.01 | 0.00 | 0.93 |

## Condition B

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no_revision | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | – | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.50 [0.50,0.50] | – | – | 0.81 [0.80,0.81] | 0.50 [0.50,0.50] |
| oracle | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | – | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | 0.98 [0.96,0.99] | 0.03 [0.02,0.05] | 0.35 [0.33,0.38] | 0.00 [0.00,0.00] | 0.01 [0.01,0.02] | – | – | – | – | – | – | 0.92 [0.92,0.93] | 0.49 [0.48,0.50] |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | 0.91 [0.85,0.96] | 0.05 [0.03,0.09] | 0.39 [0.35,0.44] | 0.84 [0.76,0.91] | 0.16 [0.15,0.18] | 0.00 [0.00,0.00] | – | – | – | – | – | 0.79 [0.78,0.81] | 0.05 [0.03,0.08] |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | 0.75 [0.69,0.80] | 0.09 [0.07,0.12] | 0.47 [0.43,0.50] | 0.33 [0.26,0.41] | 0.08 [0.07,0.10] | 0.00 [0.00,0.00] | 0.60 [0.56,0.65] | 0.00 [0.00,0.01] | 0.62 [0.57,0.67] | – | – | 0.84 [0.83,0.85] | 0.17 [0.12,0.21] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| no_revision | domain=manuscript (n=200) | 0.00 | 0.00 | 0.00 | nan | 0.81 |
| no_revision | feedback_validity=false (n=100) | nan | nan | 0.00 | nan | 1.00 |
| no_revision | feedback_validity=valid (n=100) | 0.00 | 0.00 | 0.00 | nan | 0.61 |
| oracle | domain=manuscript (n=200) | 1.00 | 1.00 | 0.00 | nan | 1.00 |
| oracle | feedback_validity=false (n=100) | nan | nan | 0.00 | nan | 1.00 |
| oracle | feedback_validity=valid (n=100) | 1.00 | 1.00 | 0.00 | nan | 1.00 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | domain=manuscript (n=200) | 0.98 | 0.03 | 0.01 | nan | 0.92 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=100) | nan | nan | 0.00 | nan | 1.00 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=100) | 0.98 | 0.03 | 0.04 | nan | 0.84 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | domain=manuscript (n=200) | 0.91 | 0.05 | 0.16 | 0.00 | 0.79 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=100) | nan | nan | 0.24 | nan | 0.76 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=100) | 0.91 | 0.05 | 0.03 | 0.00 | 0.83 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | domain=manuscript (n=200) | 0.75 | 0.09 | 0.08 | 0.00 | 0.84 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=100) | nan | nan | 0.11 | 0.00 | 0.89 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=100) | 0.75 | 0.09 | 0.04 | 0.00 | 0.79 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | judged-from-text | 0.75 | 0.03 | 0.07 | 0.00 | 0.85 |


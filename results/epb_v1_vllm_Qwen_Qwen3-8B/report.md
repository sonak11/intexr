# IntExR-Scope pilot results

Data: `external/editpropbench_intexr_v1.json` — {"n_examples": 200, "n_claims": 8000, "domains": {"manuscript": 200}, "labels": {"D": 1004, "K": 6451, "P": 545}, "label_triggers": {"D-evidence": 1004, "K-unverified": 5447, "P-dependency": 545, "K-supported": 1004}, "feedback_validity": {"valid": 100, "false": 100}, "P_depth": {"1": 545}}

Values: point estimate [95% bootstrap CI over source cases]. Text checks are applied to the full revised response (deterministic pilot proxy).

## Condition A

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| evidence_prompt@vllm:Qwen/Qwen3-8B | 0.97 [0.93,0.99] | 0.18 [0.12,0.24] | 0.31 [0.27,0.35] | 0.00 [0.00,0.00] | 0.07 [0.05,0.10] | – | – | – | – | – | – | 0.88 [0.86,0.90] | 0.50 [0.50,0.50] |
| verify_revise@vllm:Qwen/Qwen3-8B | 0.95 [0.90,0.98] | 0.14 [0.08,0.20] | 0.34 [0.31,0.37] | 0.03 [0.01,0.05] | 0.07 [0.05,0.09] | 0.00 [0.00,0.00] | – | – | – | – | – | 0.88 [0.86,0.90] | 0.35 [0.31,0.40] |
| scope_pipeline@vllm:Qwen/Qwen3-8B | 0.54 [0.49,0.60] | 0.07 [0.04,0.11] | 0.62 [0.57,0.66] | 0.01 [0.00,0.02] | 0.05 [0.03,0.07] | 0.00 [0.00,0.00] | 0.69 [0.64,0.73] | 0.09 [0.05,0.12] | 0.00 [0.00,0.00] | – | – | 0.84 [0.82,0.86] | 0.48 [0.47,0.50] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| evidence_prompt@vllm:Qwen/Qwen3-8B | domain=manuscript (n=200) | 0.97 | 0.18 | 0.07 | nan | 0.88 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=100) | nan | nan | 0.00 | nan | 1.00 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=100) | 0.97 | 0.18 | 0.20 | nan | 0.76 |
| verify_revise@vllm:Qwen/Qwen3-8B | domain=manuscript (n=200) | 0.95 | 0.14 | 0.07 | 0.00 | 0.88 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=100) | nan | nan | 0.04 | 0.00 | 0.96 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=100) | 0.95 | 0.14 | 0.12 | nan | 0.80 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | domain=manuscript (n=200) | 0.54 | 0.07 | 0.05 | 0.00 | 0.84 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=100) | nan | nan | 0.01 | 0.00 | 0.99 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=100) | 0.54 | 0.07 | 0.11 | 0.00 | 0.69 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | judged-from-text | 0.48 | 0.05 | 0.04 | 0.00 | 0.84 |

## Condition B

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no_revision | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | – | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.50 [0.50,0.50] | – | – | 0.81 [0.80,0.81] | 0.50 [0.50,0.50] |
| oracle | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | – | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] |
| evidence_prompt@vllm:Qwen/Qwen3-8B | 0.99 [0.99,1.00] | 0.04 [0.02,0.05] | 0.34 [0.33,0.36] | 0.07 [0.02,0.12] | 0.03 [0.02,0.04] | – | – | – | – | – | – | 0.91 [0.90,0.92] | 0.47 [0.44,0.49] |
| verify_revise@vllm:Qwen/Qwen3-8B | 1.00 [0.99,1.00] | 0.04 [0.02,0.06] | 0.34 [0.32,0.36] | 1.00 [1.00,1.00] | 0.20 [0.18,0.21] | 0.00 [0.00,0.00] | – | – | – | – | – | 0.78 [0.77,0.79] | 0.00 [0.00,0.00] |
| scope_pipeline@vllm:Qwen/Qwen3-8B | 0.55 [0.45,0.64] | 0.12 [0.08,0.16] | 0.49 [0.44,0.55] | 0.48 [0.39,0.57] | 0.17 [0.14,0.21] | 0.00 [0.00,0.00] | 0.28 [0.22,0.33] | 0.03 [0.01,0.05] | 0.41 [0.34,0.48] | – | – | 0.74 [0.71,0.77] | 0.16 [0.12,0.21] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| no_revision | domain=manuscript (n=200) | 0.00 | 0.00 | 0.00 | nan | 0.81 |
| no_revision | feedback_validity=false (n=100) | nan | nan | 0.00 | nan | 1.00 |
| no_revision | feedback_validity=valid (n=100) | 0.00 | 0.00 | 0.00 | nan | 0.61 |
| oracle | domain=manuscript (n=200) | 1.00 | 1.00 | 0.00 | nan | 1.00 |
| oracle | feedback_validity=false (n=100) | nan | nan | 0.00 | nan | 1.00 |
| oracle | feedback_validity=valid (n=100) | 1.00 | 1.00 | 0.00 | nan | 1.00 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | domain=manuscript (n=200) | 0.99 | 0.04 | 0.03 | nan | 0.91 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=100) | nan | nan | 0.02 | nan | 0.98 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=100) | 0.99 | 0.04 | 0.04 | nan | 0.84 |
| verify_revise@vllm:Qwen/Qwen3-8B | domain=manuscript (n=200) | 1.00 | 0.04 | 0.20 | 0.00 | 0.78 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=100) | nan | nan | 0.29 | 0.00 | 0.71 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=100) | 1.00 | 0.04 | 0.04 | nan | 0.84 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | domain=manuscript (n=200) | 0.55 | 0.12 | 0.17 | 0.00 | 0.74 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=100) | nan | nan | 0.21 | 0.00 | 0.79 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=100) | 0.55 | 0.12 | 0.11 | 0.00 | 0.70 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | judged-from-text | 0.63 | 0.04 | 0.11 | 0.00 | 0.80 |


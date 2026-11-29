# S037 — S023 official six-task result

UTC: 2026-11-29

Source run: https://github.com/bashtaalexander-cmyk/smith-kaggle-runner/actions/runs/46201097887

Official swegemma.Evaluator result: **1/6 PASS**.

PASS: rich_3454

FAIL: fastapi_14609, requests_7328, rich_3063, fastapi_15763, requests_7309

Candidate SHA-256: `985df92264f3b4157edc6b9cb096d3b696b484581dea29e67346c5a6b92c8481`.

Eval config SHA-256: `ab30ebf95690cc16e69d57407eefb5fc000aba9219741deaebb4b7533313509d`.

Per-task duration, tool calls and exit codes are in `s037_s023_official_metrics.csv`.

## Evidence file hashes

- `output/candidate-before-eval.zip` — `985df92264f3b4157edc6b9cb096d3b696b484581dea29e67346c5a6b92c8481`
- `output/official-verdicts.jsonl` — `11d41e896bf943fa7c530d45d11ea1b84b9a6923f4bd84d3fa7ab802469d8ba2`
- `output/predictions.jsonl` — `39c050c770b8dfcaca1d6066bc0bfa5adb36acbd8571b8d7078264b91534a27d`
- `output/results/logs/fastapi_14609.log` — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `output/results/logs/fastapi_15763.log` — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `output/results/logs/requests_7309.log` — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `output/results/logs/requests_7328.log` — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `output/results/logs/rich_3063.log` — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `output/results/logs/rich_3454.log` — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `output/results/traces/trace_fastapi_14609.json` — `a2f4a8bdca7e8d53652cecd7c59343958af50070d88c7835a132b0f4d98ca722`
- `output/results/traces/trace_fastapi_15763.json` — `3a371454a80c21e42f331e7b3793e7789530ab70f1c28a901c0532df53eae362`
- `output/results/traces/trace_requests_7309.json` — `1d28cd2efd241a01781d68b8dcd8989f8ab4197966d2499527a4cb5e6b443d4c`
- `output/results/traces/trace_requests_7328.json` — `b6f9ec113c9f661cd930b0c387ea65297c532a77369189340953589a4019cfa6`
- `output/results/traces/trace_rich_3063.json` — `16a57e9b648dfafb9bba836781d5191770c4416bbacdd3f70e68716df115f9e1`
- `output/results/traces/trace_rich_3454.json` — `83941e0d4b7dec4e93939db2b18ea16d8b63c36433ed86e13c820ea53d384fd6`
- `output/sample_submission/adapters/main_lora/adapter_config.json` — `75a46da2db7f3c70442e5c728f64059aff52cf64174cee7aeb3a4ec37f6e78fb`
- `output/sample_submission/adapters/main_lora/adapter_model.safetensors` — `dcbedd989af34f5201a39606e0bd4014d351a29162dd96da418782cbbe487ad9`
- `output/sample_submission/adapters/tool_lora/adapter_config.json` — `75a46da2db7f3c70442e5c728f64059aff52cf64174cee7aeb3a4ec37f6e78fb`
- `output/sample_submission/adapters/tool_lora/adapter_model.safetensors` — `dcbedd989af34f5201a39606e0bd4014d351a29162dd96da418782cbbe487ad9`
- `output/sample_submission/agent.yaml` — `c7fbbbbdc44778419be8e9f53a85800eeb17d0cf151e0846c46e107401b72034`
- `output/sample_submission/configs/sampling.yaml` — `3dab0b2506dae34ce92fef7b380d6073729104b23fe2cf66d44ac1d2f213aa6a`
- `output/sample_submission/eval_config.yaml` — `adb486b67535fa59b427b79d44dafc131176f1f1964d184e16046ed520ede02d`
- `output/sample_submission/prompts/analyzer.md` — `c762b062032cc8463015e589ad8b4f0e17296062e1b0ff1e78712eef9f5e2d43`
- `output/sample_submission/prompts/system.md` — `f1cbf7943ee9687382321b1dfd9cd88581d608c1c8b8e6ea61a763bd1a3234af`
- `output/sample_submission/sub_agents/code_analyzer.yaml` — `7a764798e36cc68aa38900256245e4aed969b5439b992c7da4105b6ebcb7e62b`
- `output/smith-edit-recovery-31b-46201097887-1.log` — `55c951931d4a999feac6ff562a85e934151fc01e4d4a40f7e7667f7667c1c3b0`
- `output/smith_edit_recovery_31b/agent.yaml` — `aafe74637bbfedf8e81f4be2e77f9b3101c84e662e8429af0a47b490e207fccd`
- `output/smith_edit_recovery_31b/eval_config.yaml` — `ab30ebf95690cc16e69d57407eefb5fc000aba9219741deaebb4b7533313509d`
- `output/smith_edit_recovery_31b/system.md` — `566577998488bcebf5f74805b1b1dc47ff6f8242eeb62755a5cd06033b7f4d5e`
- `output/submission.zip` — `985df92264f3b4157edc6b9cb096d3b696b484581dea29e67346c5a6b92c8481`
- `push.log` — `51f4043168d61f9238937259d1c674196394030239d91dc518e2d7f5872dafaa`
- `status.log` — `46c8b575ea6df7742db1c6d232a21b33de1b24f0cf733903e73a2e97379660fd`

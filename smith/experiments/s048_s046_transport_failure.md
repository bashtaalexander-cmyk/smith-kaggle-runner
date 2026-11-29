# S048 — S046 exact-ZIP transport failure

Official comparison run `46247784062` did not reach `swegemma.Evaluator`.

- GitHub job: `141298750639`
- Kaggle kernel: `alexbashta/smith-import-graph-guard-31b-46247784062-1`
- Artifact: `15305027121`
- Artifact digest: `sha256:e0d8d0a022f315f6899512445e306a7860420e5e88b58f8751f5d9580fdfb5aa`
- Approved candidate SHA-256: `dfecf3f29bda6d7017890cfd7ebd06e875a7d45d7e7151e9ce83016e03b8c546`

The GitHub runner decoded and verified the approved ZIP before `kaggle kernels push`. Kaggle accepted the private kernel, installed the official wheelhouse, loaded 129 tasks, then failed in notebook cell 2 before model/evaluator execution:

`FileNotFoundError: /kaggle/working/smith_s046_import_graph_guard.zip`

Confirmed cause: an arbitrary sidecar file in the local kernel source directory is not made available at that `/kaggle/working` path by the pushed notebook. No task was attempted and no PASS/FAIL verdict exists. This is an infrastructure failure, not an agent result.

Evidence hashes:

- `push.log`: `9b3a6e9f64ca90f135adab8bd63b4dee37c555d51fa7aa23c63d3ee89650e957`
- `status.log`: `35ff8557c4cf10806c1ad5c9fb3f5195c73240e6f671f84b94d05670baaa325c`
- Kaggle notebook log: `2950d177fcd511582386641c8b2a099312138eddbb2adb7fc2ecd8cb1c44dd71`

Infrastructure-only correction commit `695de069153ebf49b7292bcbd1bfa2e299f7b5a8` embeds the same approved ZIP bytes in the notebook source, reconstructs them in `/kaggle/working`, and repeats the SHA/CRC/root-agent checks before extraction. Candidate files and prompt are unchanged. Follow-up run: `46252216491`.


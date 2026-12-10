# RecurDyn 多体动力学案例库 | RecurDyn MBD Benchmark Cases

本仓库提供 RecurDyn 多体动力学案例、模型输入、可用参考曲线与对照记录。已验证案例和历史候选分开标记；每个候选案例目录内均有 `CASE.md`，列出来源相对路径、SHA-256 和当前验证状态。

This repository provides RecurDyn multibody cases, model inputs, available reference curves, and comparison notes. Verified cases and unverified historical candidates are kept separate.

## 已验证案例 / Verified cases

- 24 个活动对照案例 + 1 个已知输入问题的诊断案例。查看 [案例索引](CASE_INDEX.md) 和 [双求解器报告](求解器双跑整理报告_20261209.md)。
- 目录状态仍按本套案例的筛查阈值标注；这些不是通用精度认证。

## 后续候选 / Future candidates

- 另有 29 个去重后的历史 RDYN 候选，均标为**未验证**，不计入精度/速度结论。查看 [候选案例清单](CANDIDATE_CASES.md) 与 [候选清单 JSON](candidate_cases/candidate_manifest.json)。
- 4 个低层单位探针因伴随 RMD 内含机器绝对路径而跳过，详情只记录在候选清单的跳过原因中；没有把本机路径写入公开索引。
- 两份字节级重复副本和四缸 CAD 源资料未发布。

## 结果文件与复现 / Results and reuse

47 个 RecurDyn 原生 `.rplt` 文件（约 1.43 GiB）未上传；CSV 参考曲线、模型输入和设置按可用情况保留。使用案例需要兼容的 RecurDyn 安装；本仓库不包含求解器软件。

The local solver source is not part of this case-only repository. The per-case notes record the tested solver branch, base commit, and key-file fingerprints.

## 未来案例入库 / Add future cases

- [入库脚本说明](tools/README.md)；脚本默认只扫描，不复制。通过 `--apply` 生成带哈希和状态的案例包；`--publish` 会再次要求输入 `PUBLISH` 后才推送到公开 `main`。
- `.rplt`、日志、CAD 源和含机器绝对路径的模型文件默认不会发布。

## License

Original benchmark materials contributed here are licensed under [CC BY 4.0](LICENSE). RecurDyn software and trademarks are not included; third-party notices take precedence.

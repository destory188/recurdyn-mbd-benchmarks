# RecurDyn 多体动力学案例库 | RecurDyn MBD Benchmark Cases

本仓库发布可供工程师和研究者使用的 RecurDyn 多体动力学案例、输入设置、参考曲线和对照记录。案例按物理工况分组；每个案例目录包含 `案例记录.md`，说明工况差异、模型/代码指纹、计算速度、结果精度和筛查结论。

This repository provides RecurDyn multibody benchmark cases, input settings, reference curves, and comparison notes. Each case folder includes a Chinese record describing model variations, version fingerprints, runtime, accuracy, and screening result.

| 案例组 | 内容 |
|---|---|
| [`01_滑块组_精度待补_速度混合`](./01_滑块组_精度待补_速度混合/) | 曲柄滑块：固定角速度、低速力矩、力矩与重力 |
| [`02_接触参数组_精度混合_速度混合`](./02_接触参数组_精度混合_速度混合/) | 起落架：基准、软/硬接触、高阻尼、低摩擦、高刚度 |
| [`03_地面接触组_精度混合_速度偏慢`](./03_地面接触组_精度混合_速度偏慢/) | 起落架：弧面与 10°/30° 坡面 |
| [`04_平滑响应组_精度达标_速度混合`](./04_平滑响应组_精度达标_速度混合/) | 起落架：基准、轮胎力渐增、机架平滑速度 |
| [`05_载荷衍生组_精度混合_速度偏慢`](./05_载荷衍生组_精度混合_速度偏慢/) | 起落架：外力、轮轴扭矩、衬套、摩擦和机架输入变化 |
| [`99_诊断案例_已知输入无效_不计评分`](./99_诊断案例_已知输入无效_不计评分/) | 一个已知输入问题的扭矩/摩擦诊断案例，不计入能力评分 |

- 24 个活动对照模型；另有 1 个明确标记的诊断模型。
- 两份字节级重复副本和没有可运行 RDYN 的四缸 CAD 源资料未发布。
- 47 个 RecurDyn 原生 `.rplt` 结果文件（约 1.43 GiB）没有纳入仓库；已有 CSV 参考曲线、模型/设置文件和逐案记录保留。

There are 24 active comparison models and one clearly labelled diagnostic model. Byte-identical duplicates, non-runnable engine CAD files, and native `.rplt` outputs are omitted. Available CSV references, case inputs, and per-case records are included.

## 从这里开始 / Start here

- [案例索引 / Case index](CASE_INDEX.md)
- [双求解器对比 / Solver comparison](求解器双跑整理报告_20261209.md)
- [案例路径映射 / Path map](案例路径映射_20261209.json)
- 每个模型文件夹中的 `案例记录.md` / `案例记录.md` in each model folder

## 验证口径 / Comparison criteria

数据来自 2026-12-09 的 RecurDyn 2025 与 Mechanism Lab 本地求解器双跑。筛查线为最大位置误差 ≤1 mm、接触力 RMS/冲量误差 ≤5%、自研求解 CPU ≤ RecurDyn 的 1.5 倍。它们是本套案例的筛查门槛，不代表通用认证。未达标和缺少参考曲线的案例均在索引与目录名中标出。

The recorded runs compare RecurDyn 2025 with the local Mechanism Lab solver on 2026-12-09. Screening thresholds were max position error ≤1 mm, contact-force RMS/impulse error ≤5%, and local-solver CPU time ≤1.5× RecurDyn. These are screening criteria for this case set, not a general certification. Failures and missing reference data are marked explicitly.

The solver source code is not included in this case-only repository. Per-case records include the solver branch, base commit, and key-file SHA-256 fingerprints.

## 使用与许可 / Use and license

Open each `.rdyn` file in a compatible RecurDyn installation. Use the case's companion settings and reference CSV where present. RecurDyn and its trademark belong to their respective owner; this independent case collection is not affiliated with FunctionBay.

Original benchmark model data, settings, reference CSV curves, plots, and documentation contributed here are released under **CC BY 4.0**. Attribute `destory188`, link this repository and the license, and indicate changes. See [LICENSE](LICENSE). File-specific third-party notices take precedence.

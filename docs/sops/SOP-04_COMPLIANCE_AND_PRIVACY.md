# SOP-04: 隐私脱敏、版权隔离与学术合规红线规程 (Compliance & Privacy)

> **关联文件**：[`SECURITY.md`](../../SECURITY.md)、[`NOTICE`](../../NOTICE)、[`contracts/storage_compliance_policy.json`](../../contracts/storage_compliance_policy.json)、[`db/packs/crc-tcm/LICENSE_DATA.md`](../../db/packs/crc-tcm/LICENSE_DATA.md)

## 1. 四条不可逾越的硬红线

1. **临床隐私零泄漏**：
   - 任何入仓临床病历必须来自**已公开发布且完成彻底脱敏**的开源学术基准（如 `TCM-SD`）；
   - 严禁出现患者姓名、身份证号、住院号、手机号、家庭住址、精确出生日期、未脱敏医院内部编号或私人邮箱；
   - 医院内部队列、未发表名老中医医案、受控申请库（如 PhysioNet/天池 DUA 原件）仅允许在本地 `.gitignore` 目录研究，**绝不入仓**。
2. **版权全文零侵权**：
   - 严禁提交 CSCO、NCCN、CACA、中华中医药学会等受版权保护的指南 PDF、电子书、教材 OCR 切片或付费期刊论文全文/版权摘要；
   - PubMed 文献语料仅保留公开题录（PMID/DOI/年份/期刊/标题/MeSH）与本仓原创分类标签，并剔除作者私人邮箱；
   - 指南目录仅记录官方入口 URL、检索式、公开标准编码（如公共领域 NCI CTCAE v5.0、GB/T 16751 映射）。
3. **本机信息零泄漏**：
   - 任何提交至 Git 的脚本、文档、契约、日志中严禁出现本机绝对路径（例如 `/Users/<name>/...`、`/home/<name>/...`、`C:\Users\...`）、API Key、内部服务器 IP 或 Token；
   - 由 `scripts/verify.sh` 第 5 关强制正则拦截。
4. **代码与数据许可证严格分层**：
   - 仓库代码、契约架构、ETL 脚本、CLI/MCP 与文档按 `MIT` 开源；
   - `db/packs/` 与 `db/ontology/` 内数据严格继承上游原始许可证（如 `TCM-SD` 衍生病历保持 `CC BY-NC-SA 4.0` 非商业限制，`NCI CTCAE v5.0` 保持 `Public Domain`，原创文献标注与映射保持 `CC BY 4.0`），严禁将 `CC BY-NC-SA` 数据洗白为 `MIT`。

## 2. 临床安全免责边界

- 本仓库面向**学术研究、模型训练/评测与科研课题规划**；任何基于本仓库构建的模型、Agent 或检索系统均**不构成临床医疗诊断或处方建议**，涉及真实患者诊疗与化疗剂量调整必须由执业医师依据现行权威临床指南决策。

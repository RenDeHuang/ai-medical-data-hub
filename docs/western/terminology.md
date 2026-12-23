# 西医：术语 / 本体 / 药物 / 文献（导航）

本主题已拆分到更细的文件，请优先看：

- 术语 / 本体 / 互操作标准 → [`standards.md`](standards.md)
- 药物 / 靶点 / 不良反应 / 临床试验 → [`drugs.md`](drugs.md)
- 文献 / 医学 NLP 语料 → [`nlp.md`](nlp.md)

## 快速记忆（做 AI 医疗的地基）

- **术语总枢纽**：UMLS（汇集 SNOMED CT / ICD / LOINC / RxNorm / HPO 等 200+ 词表）
- **临床概念**：SNOMED CT；**诊断编码**：ICD-10/11；**检验**：LOINC；**药品**：RxNorm；**表型**：HPO
- **数据模型**：分析层用 **OMOP CDM**，交换层用 **HL7 FHIR**，影像用 **DICOM**，建模用 **openEHR**
- **药物**：DrugBank / ChEMBL / PubChem / openFDA(FAERS) / ClinicalTrials.gov
- **文献**：PubMed / Europe PMC / PMC OA Subset

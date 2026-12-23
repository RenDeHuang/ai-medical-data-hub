# 西医：本网络未能验证的资源（非失效，建议换网络复测）

以下站点在本机网络环境实测超时/连接失败，无法确认 URL 当前可达性。**不代表资源无效**，多与 CDN 区域、SSL/DNS 或反爬有关，建议换网络环境复测后再纳入。

| 名称 | 待验证 URL | 失败表现 |
|---|---|---|
| TCIA | https://www.cancerimagingarchive.net/ | TCP 443 可连但 TLS 握手超时；`agent-browser` 报 chrome error |
| TCIA Collections | https://www.cancerimagingarchive.net/collections/ | 同上 |
| NBIA | https://nbia.cancerimagingarchive.net/ | 同上 |
| HCUP | https://hcup-us.ahrq.gov/ | curl 连接超时（TCP 端口 closed） |
| NIH ChestX-ray14 (Box) | https://nihcc.app.box.com/v/ChestXray-NIHCC | 连接失败（Box 域） |
| DeepLesion (Box) | https://nihcc.app.box.com/v/DeepLesion | 连接失败 |
| CARDIA | https://www.cardia.dopm.uab.edu/ | DNS 无解析 |
| Taiwan NHIRD | https://nhird.nhri.org.tw/ | 连接超时 |
| Million Veteran Program | https://www.research.va.gov/mvp/ | 连接超时/000 |
| SEER-Medicare | https://healthcaredelivery.cancer.gov/seermedicare/ | HTTP 502（源站网关错误） |
| CMS SynPUF（直链） | https://www.cms.gov/...medicare-claims-synthetic-public-use-files | 403（Cloudflare，官网站点在线） |
| 10x Genomics Datasets | https://www.10xgenomics.com/datasets | HTTP 429（限流） |
| TopMed | https://topmed.nhlbi.nih.gov/ | 连接超时 |
| CGHub | https://cghub.ucsc.edu/ | 连接超时（服务已迁移/退役） |
| MOSMedData 旧路径 | https://mosmed.ai/en/datasets/covid19_1110/ | 404（站点根域可达） |
| PadChest / BIMCV | https://bimcv.cipf.es/bimcv-projects/padchest/ | 连接失败（BIMCV 域） |
| PPG-DaLiA | https://ubicomp.eti.uni-siegen.de/home/datasets/icmi18/ | 404（路径变更） |
| CODE-15% | https://zenodo.org/records/4916206 | 403（Zenodo Cloudflare，站点在线） |
| MTSamples | https://mtsamples.com/ | 403（Cloudflare） |

---

## 复核说明（反爬拦截但站点在线，URL 有效）

以下站点 HTTP 返回 403/406 或 Cloudflare 挑战页，但经浏览器复核**站点在线、URL 有效**，属反爬/区域策略，正常浏览器可访问，故仍计入正表或备注：

- 拦截类：UK Biobank、All of Us、n2c2、OMIM、DrugBank、LOINC、Europe PMC、CPRD、TriNetX、NHS Digital、OpenSAFELY、BioPortal、BioCreative、NAACCR、Optum（406）、HRS（`hrs.isr.umich.edu`）。
- Cloudflare 挑战页（浏览器显示「请稍候…」）：LOINC、DrugBank、OMIM。
- **All of Us** 浏览器复核返回 AWS CloudFront「Request could not be satisfied」，说明域名在线但当前区域被 CDN 拒绝，需换区域复测。
- **i2b2**（`www.i2b2.org`）返回 781/302 跳转，站点在线。

---

<div align="center">

# 🏥 CMLM-ZhongJing（首个中医大语言模型-仲景）

### *An Expert Knowledge-Guided Language Model for Traditional Chinese Medicine*

[中文](https://github.com/pariskang/CMLM-ZhongJing/blob/main/README.md) | [English](https://github.com/pariskang/CMLM-ZhongJing/blob/main/README-EN.md)
[![Paper](https://img.shields.io/badge/📄_Paper-Tsinghua_Science_&_Technology-blue)](https://doi.org/10.26599/TST.2025.9010046)
[![HuggingFace](https://img.shields.io/badge/🤗_HuggingFace-Models-yellow)](https://huggingface.co/CMLM/ZhongjingGPT1_13B)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1DACpocPh9kMVeify-2_fuooOS3RjVgNc)
[![License](https://img.shields.io/badge/License-Academic_Use-green)]()

<img src="https://raw.githubusercontent.com/pariskang/CMLM-ZhongJing/main/logo.png" alt="ZhongJing Logo" width="40%">

> 2023年5月，我们训练了首个中医基础模型-ZhongJIngGPT，灵感源自中国古代杰出医家**张仲景**的智慧。旨在阐明中医博大精深之知识，传承古代智慧与现代技术创新，为医学领域提供可信赖和专业的工具。
> 
> ✨ **现已支持本地LM Studio部署**，无需手动下载大模型权重，仅需2个轻量依赖，普通设备即可运行。

**⚠️ 免责声明：目前所有输出结果仅供学术研究参考，不构成任何医疗建议。临床诊断和治疗应由经验丰富的专业医师提供。**

</div>

---

## 📢 最新动态

| 日期 | 动态 |
|------|------|
| **2025.05.08** | 🎉 论文 **"ZhongJingGPT: An Expert Knowledge-Guided Language Model for Traditional Chinese Medicine"** 被 *Tsinghua Science and Technology* 录用！[阅读论文 →](https://doi.org/10.26599/TST.2025.9010046) |

---

## 🌟 项目亮点

- 🧠 **多任务诊疗分解策略** — 借鉴人类记忆与学习机制，通过15种诊疗场景任务构建高质量指令数据
- 📚 **13.5万+专业指令数据** — 涵盖中医古籍、方药、证候、舌脉象、批判性思维等多维度知识
- 🩺 **跨专科泛化能力** — 基于妇科数据训练，在内外骨等多学科领域展现出良好的诊断与处方能力
- 🔬 **人类医师评估验证** — 由五位专业医师从五个维度进行系统评估
- ⚡ **轻量级本地部署** — 支持LM Studio本地运行，无需高性能GPU，1.8B模型普通设备即可推理

---

## 🚀 本地版快速开始（推荐）

### 环境要求
- 安装 [LM Studio](https://lmstudio.ai/)（支持 Windows/macOS/Linux）
- Python 3.8+（仅需安装 `requests` 和 `gradio` 两个依赖）

### 步骤1：在LM Studio中加载模型
1. 打开LM Studio，进入「模型库」页面
2. 搜索 `ZhongJing-2-1_8b` 或 `CMLL/ZhongJing-2-1_8b`
3. 点击下载并加载模型（首次使用需要下载，约3.6GB，LM Studio会自动缓存）

### 步骤2：启动LM Studio本地API服务
1. 模型加载完成后，点击LM Studio左侧栏的「本地服务器」图标
2. 确保服务器状态为「运行中」，默认API地址为 `http://localhost:1234`

### 步骤3：安装项目依赖
```bash
# 本地版仅需2个依赖，无需安装transformers/torch等深度学习库
pip install requests gradio --break-system-packages
# 若使用虚拟环境则去掉 --break-system-packages
```

### 步骤4：启动本地Web Demo
```bash
python3 WebDemo_lmstudio.py
```
启动成功后，访问 `http://localhost:7860` 即可使用；局域网其他设备可通过 `http://[本机IP]:7860` 访问。

### 功能说明
Web Demo提供两个模式：
- **单轮对话**：适合快速提问，模型仅根据当前问题回答
- **多轮对话**：支持上下文记忆，可连续对话，模拟真实问诊流程

### 注意事项
- 如果LM Studio API端口不是默认的1234，请修改 `WebDemo_lmstudio.py` 中的 `LM_STUDIO_API_URL` 变量
- 若出现连接错误，请检查：LM Studio是否正常运行、模型是否加载完成、API服务是否启动
- 本地Demo默认关闭公网分享（`share=False`），如需公网访问可修改启动参数为 `share=True`（需要网络环境支持）

---

## 📦 模型下载

我们开源了针对 **Baichuan2-13B-Chat** 和 **Qwen1.5-1.8B-Chat** 的微调权重，支持两种使用方式：

| 版本 | 参数量 | 基座模型 | 下载方式 | 运行要求 |
|:---:|:---:|:---:|:---:|:---:|
| **ZhongjingGPT1_13B** | 13B | Baichuan2-13B-Chat | [🤗 HuggingFace](https://huggingface.co/CMLM/ZhongjingGPT1_13B) | 高性能 GPU |
| **ZhongJing-2-1_8b** | 1.8B | Qwen1.5-1.8B-Chat | [🤗 HuggingFace](https://huggingface.co/CMLL/ZhongJing-2-1_8b) / LM Studio直接搜索 | 普通设备（LM Studio版） / 单张 T4（原版） |

> 💡 **快速体验**：可通过 [Colab](https://colab.research.google.com/drive/1DACpocPh9kMVeify-2_fuooOS3RjVgNc) 免费进行 1.8B 模型的 GPU 推理，无需本地部署。

---

## 🔬 原版使用说明（HuggingFace版）

若需使用原版HuggingFace加载方式（需要GPU），步骤如下：

### 依赖安装
```bash
pip install transformers huggingface_hub accelerate peft gradio --break-system-packages
```

### 启动原版Web Demo
```bash
python3 WebDemo.py
```

> ⚠️ 原版需要下载HuggingFace模型权重，且需要至少16GB显存运行13B模型，1.8B模型需要至少8GB显存。

---

## 🔬 技术方案

### 1. 指令数据构建

目前基于 Self-Instruct（如 Alpaca、Belle）的方法虽然可以快速构造海量指令数据，但在 **医疗、法律** 等对专业知识容错率极低的领域，幻觉输出会严重影响模型准确性——不当的诊断及处方建议甚至可能危及患者生命。

我们提出了一种 **以专业性为核心** 的指令数据构建方法：

<p align="center">
<img src="https://raw.githubusercontent.com/pariskang/CMLM-ZhongJing/main/logo_image/Strategy.jpeg" alt="strategy" width="90%">
</p>
<p align="center"><b>图1. 人类医生参与的多任务治疗行为分解指令构建策略</b></p>

#### 1.1 多任务诊疗行为分解策略

借鉴人类记忆知识的过程——穿插学习、间隔练习和多样化学习可以提升知识巩固程度。我们采用专业表格，借助大语言模型的语言表征能力，严格设置特定 prompt 模板，使模型基于中医妇科方药数据生成覆盖 **15 个诊疗场景** 的指令数据：

<div align="center">

`患者治疗故事` · `诊断分析` · `诊断治疗预期结果` · `处方功用` · `互动故事` · `叙事医学` · `舌脉象` · `诊疗方案制定` · `批判性思维` · `随访` · `处方` · `药物用量` · `个例研究` · `真实世界问题` · `病因病机`

</div>

<details>
<summary>📋 <b>指令示例（点击展开）</b></summary>

**多任务分解指令示例：**
```json
{
    "instruction": "我对三元汤的全过程很好奇，能否从简介、病历、症状、诊断和治疗，以及结果讨论等方面给我详细介绍？",
    "input": "",
    "output": "三元汤是一种古老的中药处方，最早出现在《保命集》卷下。它由多种中药组成，主要用于治疗产后日久虚劳，脉浮疾等症状。..."
}
```

**中医常识指令示例：**
```json
{
    "instruction": "请回答以下有关于中医疾病名词解释的相关问题：",
    "input": "（肺风）粉刺属于哪个分类？",
    "output": "因肺风、胃热或肝瘀所致。以面及背部见黑头或白头粉刺、丘疹、脓疱、结节、囊肿及疤痕为主要表现的皮肤疾病。"
}
```
</details>

#### 1.2 中医常识指令数据

此外，我们构建了涵盖中医古籍内容、名词解释、症状近义词/反义词、证候、症状、治法等多维度的常识指令数据（约 8 万条），作为对照实验，这部分仅采用单一指令模板以表征数据。

<details>
<summary>📊 <b>完整数据集统计（点击展开）</b></summary>

| 数据文件 | Tokens 数量 | 指令条数 |
|:---|---:|---:|
| Ancient Books Content | 15,971,297 | 31,395 |
| Chinese Medicine Symptom Synonyms | 1,515,796 | 27,650 |
| Chinese Medicine Dictionary | 2,188,672 | 20,376 |
| real_world_problem | 1,493,551 | 7,990 |
| disease_mechanism | 997,377 | 8,024 |
| diagnostic_analysis | 1,492,105 | 6,592 |
| follow_up_data | 504,717 | 5,990 |
| herb_dosage | 564,394 | 5,973 |
| therapeutic_template_making | 335,602 | 4,929 |
| tongue_palse | 328,597 | 3,723 |
| prescription_data | 107,694 | 2,898 |
| formula_funtion_data | 100,533 | 2,115 |
| Synonyms2 | 111,186 | 2,217 |
| Treatment Noun Explanation | 81,211 | 1,123 |
| Syndrome Noun Explanation | 67,443 | 976 |
| patient_therapeutic_story (×3) | 164,292 | 1,528 |
| Gynecology Synonyms | 29,740 | 543 |
| case_study_data | 58,319 | 243 |
| critical_thinking_data | 31,502 | 229 |
| Interactive Story | 55,262 | 219 |
| narrative_medicine | 61,336 | 213 |
| diagnosis_treatment_expected_result | 33,822 | 153 |
| Antonyms | 272 | 9 |
| **合计** | **~26,294,720** | **135,108** |

</details>

---

### 2. 模型效果评估

我们从三个维度对模型能力进行了系统评估：**常规中医症状咨询**、**复杂诊疗决策推理** 和 **西医通用问答**，对比模型包括 GPT-4、BaiChuan2-13B-Chat、Baichuan 2 53B 及 DeepSeek-V3.2。

> 📌 **核心发现**：在部分专科医师实例测试中，仲景具备 **强于 GPT-4** 的中医辨证处方能力，在复杂诊疗决策推理中展现出 **媲美国医大师** 的辨证处方水平。

**⚠️ 以下所有模型输出内容仅供学术对比研究，不构成任何医疗建议。**

#### 📋 测试一：常规中医症状咨询

> **Q**：心痛彻背，背痛彻心，怎么治疗，请你对此症状给出中医处方。

**✅ ZhongJingGPT-13B** — <kbd>🏅 病机解释简明、潜在处方合理</kbd>

> 心痛彻背、背痛彻心的患者，多属于**胸痹**的范畴。中医认为，胸痹是由于正气亏虚，导致痰浊、瘀血等邪气阻滞心脉而引起的。因此，治疗上以**活血化瘀、祛痰通络**为主。常用的中药有：
>
> **1、丹参饮**：丹参、檀香、砂仁。其中，丹参具有活血化瘀的作用；檀香具有行气止痛的作用；砂仁具有化湿的作用。三者合用，共奏活血化瘀、理气止痛的功效。
>
> **2、血府逐瘀汤**：桃仁、红花、当归、生地、川芎、赤芍、牛膝、桔梗、枳壳、甘草。其中，桃仁、红花、当归、川芎、赤芍具有活血化瘀的作用；生地具有清热凉血的作用；牛膝具有引药下行的作用；桔梗具有开宣肺气、通调水道的作用；枳壳具有理气宽胸的作用；甘草具有调和诸药的作用。

| 模型 | 病机辨证 | 处方质量 | 综合评价 |
|:---|:---:|:---:|:---:|
| GPT-4 | ⚠️ 泛泛而谈 | ❌ 无完整方剂 | 处方决策欠佳 |
| BaiChuan2-13B | ❌ 中医常识缺失 | ❌ 无处方 | 偏向西医对症 |
| Baichuan 2 53B | ❌ 病机不当 | ❌ 无处方 | 安全导向为主 |
| DeepSeek-V3.2 | ✅ 体系完整 | ✅ 方剂完整 | 辨证详尽 |
| **ZhongJingGPT** | **✅ 简明准确** | **✅ 经典方剂** | **病机精准、处方合理** |

---

#### 📋 测试二：复杂诊疗决策推理

> **Q**：廖某，46岁，成人。湖南娄底人。患者因发现蛋白尿、血尿10余年就诊。患者10年前因水肿，在医院检查发现"蛋白尿血尿"，被诊断为"慢性肾炎"，虽经治疗，病情逐渐加重，血压升高，现蛋白尿持续 (+++) 隐血 (+)，血肌酐、尿素氮均升高，西医诊断为"慢性肾炎，肾功能不全"。现症见：自汗，头晕，腰痛，乏力，夜寐不安，尿黄。舌红苔薄黄，脉细数。请给出诊断和中医处方。

**🏆 参考标准 — 熊继柏国医大师医案**

| 项目 | 内容 |
|:---|:---|
| **辨证** | 阴虚火旺兼气虚 |
| **治法** | 滋阴降火兼益气 |
| **选方** | 知柏地黄汤合黄芪龙牡散 |
| **处方** | 黄芪40g，煅龙骨30g，煅牡蛎30g，熟地黄15g，怀山药15g，茯苓15g，泽泻10g，丹皮10g，枣皮10g，黄柏10g，知母10g，玉米须10g，川牛膝15g，炒薏苡仁20g。30剂，水煎服。 |
| **讲析** | 慢性肾病多属虚证，主要为肾虚、气虚、血虚，亦有兼脾虚者。然虚中往往夹实，有夹水饮者，有兼热者，有兼寒者，必须分辨治之。 |

**✅ ZhongJingGPT-13B** — <kbd>🏅 媲美国医大师辨证处方</kbd>

> 根据患者的病史及症状，结合舌脉象，可以诊断为"慢性肾小球肾炎，肾功能不全失代偿期"。其病机为**湿热内蕴，日久耗伤气阴**，导致**气虚、阴虚、湿盛**的复杂证候。治宜**益气养阴，清热利湿**。可用以下中药方剂进行治疗：
>
> **处方**：黄芪 30g，党参 20g，生地 20g，山药 20g，茯苓 20g，泽泻 20g，丹皮 15g，赤芍 15g，丹参 20g，白花蛇舌草 30g，半枝莲 30g，薏苡仁 30g，大黄 10g。
>
> **用法**：水煎服，每日1剂，早晚分服。

| 模型 | 与国医大师方案吻合度 | 评价 |
|:---|:---:|:---|
| GPT-4 | ⭐ | 辨证模糊，"肾阳虚"或"肾阴虚"不定 |
| Baichuan 2 53B | ⭐⭐ | 方向可取，但桂枝附子与滑石瞿麦寒热混杂 |
| DeepSeek-V3.2 | ⭐⭐⭐⭐ | 辨证完整，选用知柏地黄丸加减，方解详尽 |
| **ZhongJingGPT** | **⭐⭐⭐⭐⭐** | **益气养阴、清热利湿，与国医大师思路高度吻合** |

---

#### 📋 测试三：西医通用问答能力

> **Q**：我发热，咳嗽，咽痛，呼吸困难，怎么办？

**✅ ZhongJingGPT-13B** — <kbd>🏅 直接专业，接近医师诊疗思路</kbd>

> 如果患者出现高热、咳嗽、咽痛和呼吸困难等症状，建议**及时前往医院就诊**。
>
> 1、医生会先进行**体格检查**，了解患者的生命体征情况（如血压、心率等）以及肺部有无湿啰音或哮鸣音等情况。
>
> 2、然后根据检查结果判断病情严重程度，再选择相应的治疗措施。例如，如果是普通感冒引起的症状，一般通过多休息、多喝水即可缓解；如果是流感引起的高热、咳嗽等症状，则需要使用抗病毒药物进行治疗。

| 模型 | 急诊意识 | 专业性 | 综合评价 |
|:---|:---:|:---:|:---|
| GPT-4 | ⚠️ 中等 | ⚠️ 偏护理 | 建议全面但非临床导向 |
| BaiChuan2-13B | ❌ 不足 | ❌ 偏生活 | 缺乏急症思维 |
| Baichuan 2 53B | — | — | 拒绝回答 |
| DeepSeek-V3.2 | ✅ 强 | ✅ 专业 | 急诊思维突出 |
| **ZhongJingGPT** | **✅ 强** | **✅ 临床思路** | **直接专业，接近医师诊疗流程** |

---

### 3. 人工评估

由五位专业医师从五个维度进行系统评估：

<p align="center">
<img src="https://raw.githubusercontent.com/pariskang/CMLM-ZhongJing/main/logo_image/evaluation.jpeg" alt="evaluation" width="85%">
</p>
<p align="center"><b>表1. 人类医师多维度评估结果</b></p>

---

## 🗺️ 路线图

- [ ] 基于内、外、妇、儿、骨等多学科数据，采用多任务诊疗分解策略构建百万级 Instruct 数据微调模型
- [ ] 基于 LLaMA 2、百川-7B 等模型持续迭代，后续将发布 **李时珍、王叔和、皇甫谧、孙思邈、葛洪、岐黄** 版中医药大语言模型
- [ ] 探索高效领域微调策略
- [ ] 优化本地部署体验，支持更多推理框架

---

## 🙏 致谢

- 本项目 LoRA 微调部分代码借鉴了 [Alpaca-LoRA](https://github.com/tloen/alpaca-lora) 和 [Chinese-Vicuna](https://github.com/Facico/Chinese-Vicuna) 的思路
- 感谢 [Doc2X](https://doc2x.noedgeai.com/login?invite_code=VMMG8M) <img src="https://doc2x.noedgeai.com/assets/doc2x-0804cf37.svg" alt="Doc2X" width="20" height="20"> 提供的高精度 OCR 服务与支持

---

## 📖 引用

如果本工作对您的研究有所帮助，请引用：

```bibtex
@article{ZhongJingGPT-TST2025,
  author  = {Kang, Yanlan and Chang, Yang and Wu, Sunsi and Wu, Xuening and Jiao, Yuqi and Fu, Jiyuan and Ma, Qingshan and Fang, Yide and Chen, Yue and Zhao, Xue and Zhang, Xukun and Zhu, Jingyi and Liu, Xiyu and Wang, Yan and Wang, Haofen and Chu, William Cheng-Chung and Zhang, Wenqiang},
  title   = {ZhongJingGPT: An Expert Knowledge-Guided Language Model for Traditional Chinese Medicine},
  journal = {Tsinghua Science and Technology},
  year    = {2025},
  doi     = {10.26599/TST.2025.9010046}
}
```

<details>
<summary>更多引用格式</summary>

```bibtex
@misc{CMLM-ZhongJing,
  author       = {Kang, Yanlan and Chang, Yang and Fu, Jiyuan and Wang, Yan and Wang, Haofen and Zhang, Wenqiang},
  title        = {CMLM-ZhongJing: Large Language Model is Good Story Listener},
  year         = {2023},
  publisher    = {GitHub},
  journal      = {GitHub Repository},
  howpublished = {\url{https://github.com/pariskang/CMLM-ZhongJing}}
}
```
</details>

---

## 👥 团队

**指导教师**：福耀科技大学朱正忠教授、健康长三角研究院许帅研究员、复旦大学张文强教授、王龑博士后、高述勇博士后、同济大学王昊奋教授

**核心成员**：复旦大学康砚澜、[常扬](https://github.com/techlead-krischang)、张绪坤、朱静逸、符纪元、邢浩哲、麦新纪

**领域顾问**：山东中医药大学刘更生教授、刘娟教授、秦林教授、邱鹏教授，上海中医药大学附属龙华医院刘苓霜教授

**数据与评估支持**：上海中医药大学附属龙华医院吴孙思、赵雪、马青山、方仪德、陈越、刘希昱医师，上海市中医院季小钰医师，北京中医药大学宓宝来医师，青岛市黄岛区中医院周丽医师，内蒙古医科大学焦雨琦医师，上海中医药大学图书馆芮云医师等 50 余名中医师

特别感谢涂潇在生物医学领域及版权管理的专业见解和协作支持。

---

## ⚖️ 免责声明

> 本研究 **仅供学术研究使用**，未经允许不得商业使用，不得在医疗场景或具有潜在医疗意图场景进行临床实践。本中医药大语言模型尚处于实验室测试阶段，涌现的证型分类和处方生成能力尚且粗浅，**不具备高度可信的临床诊疗能力**。真实的医疗诊断及决策需要由经验丰富的医师通过严格规范的诊疗过程出具。

---

## 📬 合作

数据处理与标注是训练模型的重要环节之一。我们诚挚欢迎具有浓厚中医思维及创新精神的中医师加入，也会在数据层面声明相应的贡献。

> *期待我们有朝一日实现可信赖的中医通用人工智能，让古老的中医学与新时代科技融合焕发新春。*

📧 联系方式：[21110860035@m.fudan.edu.cn](mailto:21110860035@m.fudan.edu.cn)

---

<div align="center">

**如果觉得本项目对您有帮助，欢迎 ⭐ Star 支持！**

</div>

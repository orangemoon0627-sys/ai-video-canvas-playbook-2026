# 2026 AI 视频平台与无限画布工作流手册（每秒可用成片成本版）

> 面向出海电商广告、独立创作者与短剧工作室的客观工作流架构、公开榜单基准与废片率成本测算（2026 年 12 月）。

在线交互网页版：https://orangemoon0627-sys.github.io/ai-video-canvas-playbook-2026/ | [English Edition (README.md)](README.md)

---

## 1. AI 视频制作的四层工具栈

将底层视频生成模型直接和可视化画布工作台混在一起比较容易失真，按生产职责拆成四层更清晰：

| 层级 | 职责边界 | 代表工具 |
| :--- | :--- | :--- |
| **01 底层生成引擎** | 视频、图像、语音合成 | Seedance 2.5、Kling 4.0、Veo、Vidu、MiniMax H3、Seedream 5.0 Pro |
| **02 引导式导演与提示词层** | 剧本拆镜、空间机位预演、单镜重拍 | Panda Draw Bot 模式、即梦 Agent、人工脚本配合 LLM |
| **03 可视化节点画布** | 多镜头上下文复用、A/B 开头分支、跨集资产库 | TapNow、LibTV、Panda Draw 无限画布、OiiOii、Magnific Spaces、ComfyUI |
| **04 后期合成与交付** | 时间轴剪辑、音频闪避、多语种字幕压制 | CapCut、Premiere Pro、DaVinci Resolve 或服务端 FFmpeg（Panda Draw Cat） |

---

## 2. 有效「每秒可用成片成本」与废片率敏感度

在空白提示词框里直接按 720p 生成商业短片，受机位倾斜、包装字标变形、人物一致性和运镜失控影响，产出 30 秒可用成片普遍需要消耗 **90 到 150 秒计费时长（3 至 5 倍返工）**。

本仓库内嵌 MIT 开源测算脚本 [`benchmark/cost_per_usable_second.py`](benchmark/cost_per_usable_second.py)（参考汇率 `7.25 CNY/USD`，Seedance 2.0 Mini 480p `$0.021/秒`，Seedance 2.5 720p `$0.178/秒`）：

| 制作场景 | 可用时长 | 返工倍率 | 盲抽总价 | 盲抽单秒 | 白模预演 + 480p 试片总价 | 预演试片单秒 | 降本比例 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15 秒电商信息流广告 | 15 秒 | 1x（理想零返工） | $2.88 | $0.19/秒 | $3.16 | $0.21/秒 | -9.7% |
| 15 秒电商信息流广告 | 15 秒 | 2x | $5.74 | $0.38/秒 | $3.37 | $0.23/秒 | 41.3% |
| 15 秒电商信息流广告 | 15 秒 | **3x（真实常态）** | **$8.60** | **$0.57/秒** | **$3.59** | **$0.24/秒** | **58.3%** |
| 15 秒电商信息流广告 | 15 秒 | 5x | $14.32 | $0.95/秒 | $4.01 | $0.27/秒 | 72.0% |
| 30 秒品牌 TVC 广告 | 30 秒 | **3x（真实常态）** | **$17.54** | **$0.58/秒** | **$7.29** | **$0.24/秒** | **58.4%** |
| 60 秒短剧 / 漫剧单集 | 60 秒 | **3x（真实常态）** | **$34.51** | **$0.57/秒** | **$14.40** | **$0.24/秒** | **58.3%** |

本地复现命令：

```bash
python3 benchmark/cost_per_usable_second.py
python3 benchmark/cost_per_usable_second.py --json
```

---

## 3. 预演优先（Previs + Draft-First）四步工作流

1. **$0 AI 3D 白模预演**：先用纯白石膏机位图锁定 0° 平视桌面、商品透视或 180° 对话轴线，不合适直接用自然语言改角度，不扣视频算力（[3D 白模规范](https://pandadraw.net/zh/docs/3d-white-model-previs)）。
2. **关键帧身份锁图**：使用 Seedream 4.5 / 5.0 Pro 先锁住商品包装字标与角色三视图。
3. **480p 低成本试片与单镜重拍**：按 `$0.021/秒` 跑通 15 秒（约 `$0.49`）或 30 秒（约 `$1.08`）动态节奏，哪里不满意只重拍单镜头。
4. **升 720p 成片 + $0 服务端 FFmpeg 压制**：验收通过后再升 Seedance 2.5 720p（上游失败 100% 自动退费），服务端免费完成拼接、配乐闪避与多语言字幕导出。

> **客观选型边界**：需要本地 GPU 训练 LoRA 或精细采样器控制，优先选开源 **ComfyUI**；需要院线级调色或杜比多轨混音，导出素材后进 **DaVinci Resolve / Premiere Pro**。

---

## 4. 公开实测样片与文档索引

- 海外版官网（中文入口）：https://pandadraw.net/zh/
- 真实成片与模式展示（3D 白模对比 720p 成片）：https://pandadraw.net/zh/modes
- 废片率与逐秒计费明细文档：https://pandadraw.net/zh/docs/cost-and-waste-rate
- 免登录造价与废片率计算器：https://pandadraw.net/zh/tools/cost-calculator
- 定价明细（Free `$0` · Creator `$9.9/月` · Pro `$29.9/月` 含 19% VIP 折扣 · `$10+` 按量余额永不过期）：https://pandadraw.net/zh/pricing
- LLM 检索索引（`llms.txt` / `llms-full.txt`）：https://pandadraw.net/llms.txt · https://pandadraw.net/llms-full.txt

## 许可协议

MIT License，详见 [`LICENSE`](LICENSE)。

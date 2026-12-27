# 16688 店铺列表 / 16688 Shop List

公开的 16688（16688.com.cn）卡密/虚拟商品平台店铺名录快照，由索引爬虫从平台公开接口采集整理，定期更新。

A public snapshot of shops on 16688 (16688.com.cn), a Chinese digital-goods / card-key marketplace. Collected from the platform's public shop API and refreshed periodically.

## 当前快照 / Current snapshot

| 指标 / Metric | 数值 / Value |
| --- | --- |
| 活跃店铺（status=ok） / Active shops | 23,944 |
| 有商品的店铺 / Shops with goods | 6,771 |
| 店铺详情标注商品数合计 / Sum of item_count | 115,510 |
| 销量合计 / Sum of sales_count | 910,031 |
| 快照时间 / Snapshot date | 2026-12-27 |

> 说明：列表由平台公开接口及公开网页线索整理而成，并非全量收录；部分店铺可能尚未收录或已失效，数字随更新变化，以 `data/stats.json` 为准。
>
> Note: This list is compiled from the platform's public API and publicly available web sources. It is not exhaustive; some shops may be missing or no longer active. See `data/stats.json` for live numbers.

## 文件 / Files

- `data/shops.csv` — 活跃店铺列表（CSV，UTF-8），按商品数降序
- `data/shops.json` — 同一份数据的 JSON 数组
- `data/stats.json` — 统计与生成时间
- `scripts/export_shops.py` — 从 `index16688.db` 重新导出上述文件

### 字段 / Fields

| 字段 / Field | 说明 / Description |
| --- | --- |
| `shop_no` | 平台店铺编号 / Platform shop number |
| `alias` | 店铺别名（用于访问链接） / Shop alias used in the URL |
| `name` | 店铺名称 / Shop name |
| `url` | 店铺主页链接 / Shop home URL |
| `item_count` | 店铺详情接口返回的商品数（可能滞后或为 0） / Item count reported by shop detail API (may lag or be 0) |
| `sales_count` | 店铺详情接口解析出的销量 / Sales count parsed from shop detail |
| `region` | 商家地区 / Merchant region |
| `status` | 最近一次复核状态（`ok` 表示存活） / Last verification status (`ok` = alive) |
| `discovered_from` | 发现来源 / Discovery source |
| `last_verified_at` | 最近一次复核时间（UTC+8） / Last verified time (UTC+8) |

## 免责声明 / Disclaimer

数据来自平台公开接口，仅供学习、研究及索引用途，不保证完整性与准确性；店铺状态和商品数可能随时变化。请遵守目标网站的使用条款与 robots 协议，勿用于高频请求或滥用。

Data is collected from public endpoints for research and indexing purposes only, with no guarantee of completeness or accuracy. Shop status and counts may change at any time. Respect the target site's terms of service and robots policy; do not use this data for abusive or high-frequency requests.

## 许可 / License

本仓库采用 [MITNC-1.1](LICENSE)（MIT + No Capture License，前称 MIT + NO CLAUDE License）：保留 MIT 式的宽松授权，允许使用、复制、修改、分发和商用，但将符合排除条件的 AI 实验室及其关联方、代理和爬虫排除在授权范围之外，并保留文本与数据挖掘权利。MITNC 中的 “NC” 指 No Capture，不是 NonCommercial。完整条款见 [LICENSE](LICENSE)。

Licensed under [MITNC-1.1](LICENSE) (MIT + No Capture License, formerly MIT + NO CLAUDE License): MIT-style permissive rights to use, copy, modify, distribute and sell the work for everyone except excluded AI labs and their affiliates, agents and crawlers; text and data mining rights are expressly reserved. "NC" stands for No Capture, not NonCommercial. See [LICENSE](LICENSE).

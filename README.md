# 16688 店铺列表 / 16688 Shop List

公开的 16688（16688.com.cn）卡密/虚拟商品平台店铺名录快照，由索引爬虫从平台公开接口采集整理，定期更新。

A public snapshot of shops on 16688 (16688.com.cn), a Chinese digital-goods / card-key marketplace. Collected from the platform's public shop API and refreshed periodically.

## 当前快照 / Current snapshot

| 指标 / Metric | 数值 / Value |
| --- | --- |
| 活跃店铺（status=ok） / Active shops | 8,488 |
| 有商品的店铺 / Shops with goods | 2,694 |
| 店铺详情标注商品数合计 / Sum of item_count | 66,481 |
| 销量合计 / Sum of sales_count | 783,755 |
| 快照时间 / Snapshot date | 2026-12-26 |

> 说明：列表来自 `S100000`–`S999999` 号段枚举（当前扫到约 `S403000`，其余号段因平台 WAF 限流暂停，解封后继续补全），加上种子链接、外链互导和网页档案等来源。数字会随更新变化，以 `data/stats.json` 为准。
>
> Note: The list comes from enumerating the `S100000`–`S999999` range (currently scanned up to ~`S403000`; the rest is paused due to platform WAF rate-limiting and will resume later), plus seed links, cross-links and web archives. See `data/stats.json` for live numbers.

## 文件 / Files

- `data/shops.csv` — 活跃店铺列表（CSV，UTF-8），按商品数降序
- `data/shops.json` — 同一份数据的 JSON 数组
- `data/stats.json` — 统计与生成时间
- `scripts/export_shops.py` — 从 `index16688.db` 重新导出上述文件

### 字段 / Fields

| 字段 / Field | 说明 / Description |
| --- | --- |
| `shop_no` | 平台店铺编号（`S` + 6 位数字） / Platform shop number |
| `alias` | 店铺别名（用于访问链接） / Shop alias used in the URL |
| `name` | 店铺名称 / Shop name |
| `url` | 店铺主页链接 / Shop home URL |
| `item_count` | 店铺详情接口返回的商品数（可能滞后或为 0） / Item count reported by shop detail API (may lag or be 0) |
| `sales_count` | 店铺详情接口解析出的销量 / Sales count parsed from shop detail |
| `region` | 商家地区 / Merchant region |
| `status` | 最近一次复核状态（`ok` 表示存活） / Last verification status (`ok` = alive) |
| `discovered_from` | 发现来源 / Discovery source |
| `last_verified_at` | 最近一次复核时间（UTC+8） / Last verified time (UTC+8) |

## 更新方法 / How to update

```bash
# 1. 从服务端导出一份一致的 SQLite 快照（或直接使用已有的 index16688.db）
#    Export a consistent SQLite snapshot on the server (or use an existing index16688.db)

# 2. 生成 CSV / JSON / stats
python scripts/export_shops.py path/to/index16688.db --out data

# 3. 提交更新
git add data && git commit -m "Update shop list" && git push
```

导出脚本只读数据库，不会修改源文件。默认只导出 `status='ok'` 的店铺；加 `--include-not-found` 可包含已失效记录。

The exporter opens the database read-only. By default only `status='ok'` shops are exported; pass `--include-not-found` to include dead entries.

## 免责声明 / Disclaimer

数据来自平台公开接口，仅供学习、研究及索引用途，不保证完整性与准确性；店铺状态和商品数可能随时变化。请遵守目标网站的使用条款与 robots 协议，勿用于高频请求或滥用。

Data is collected from public endpoints for research and indexing purposes only, with no guarantee of completeness or accuracy. Shop status and counts may change at any time. Respect the target site's terms of service and robots policy; do not use this data for abusive or high-frequency requests.

#!/usr/bin/env python3
"""Export 16688 shop list from an index16688 SQLite database to CSV/JSON.

Usage:
    python scripts/export_shops.py [path/to/index16688.db] [--out data] [--include-not-found]
"""
import argparse
import csv
import json
import os
import sqlite3
import sys
from datetime import datetime, timezone, timedelta

BASE_URL = "https://www.16688.com.cn/shop/"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("db", nargs="?", default="index16688.db", help="path to index16688.db")
    ap.add_argument("--out", default="data", help="output directory")
    ap.add_argument("--include-not-found", action="store_true", help="also export shops where status != 'ok'")
    args = ap.parse_args()

    if not os.path.exists(args.db):
        print(f"db not found: {args.db}", file=sys.stderr)
        return 1
    os.makedirs(args.out, exist_ok=True)

    con = sqlite3.connect(f"file:{os.path.abspath(args.db)}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    where = "" if args.include_not_found else "where status = 'ok'"
    rows = con.execute(
        f"""
        select shop_no, alias, name, region, item_count, sales_count,
               status, discovered_from, last_verified_at
        from shops
        {where}
        order by case when status = 'ok' then 0 else 1 end,
                 coalesce(item_count, 0) desc,
                 shop_no
        """
    ).fetchall()

    shops = []
    for r in rows:
        key = (r["alias"] or "").strip() or r["shop_no"]
        shops.append(
            {
                "shop_no": r["shop_no"] or "",
                "alias": r["alias"] or "",
                "name": (r["name"] or "").strip(),
                "url": BASE_URL + key,
                "item_count": int(r["item_count"] or 0),
                "sales_count": int(r["sales_count"] or 0),
                "region": r["region"] or "",
                "status": r["status"] or "",
                "discovered_from": r["discovered_from"] or "",
                "last_verified_at": r["last_verified_at"] or "",
            }
        )
    con.close()

    csv_path = os.path.join(args.out, "shops.csv")
    fields = [
        "shop_no", "alias", "name", "url", "item_count", "sales_count",
        "region", "status", "discovered_from", "last_verified_at",
    ]
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(shops)

    json_path = os.path.join(args.out, "shops.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(shops, f, ensure_ascii=False, indent=1)
        f.write("\n")

    active = sum(1 for s in shops if s["status"] == "ok")
    with_goods = sum(1 for s in shops if s["status"] == "ok" and s["item_count"] > 0)
    stats = {
        "generated_at": datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M:%S %z"),
        "source": os.path.basename(args.db),
        "rows_exported": len(shops),
        "active_shops": active,
        "active_shops_with_goods": with_goods,
        "not_found_shops": sum(1 for s in shops if s["status"] != "ok"),
        "sum_item_count_active": sum(s["item_count"] for s in shops if s["status"] == "ok"),
        "sum_sales_count_active": sum(s["sales_count"] for s in shops if s["status"] == "ok"),
    }
    with open(os.path.join(args.out, "stats.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"exported {len(shops)} shops ({active} active) -> {csv_path}, {json_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

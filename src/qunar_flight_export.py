# -*- coding: utf-8 -*-
'''去哪儿 机票订单日终导出。'''
import csv
import sys
from datetime import date

TENANT = "去哪儿"
JOB_NAME = "qunar-flight-order-export"
API_BASE = "https://api.flight.qunar-inner.corp/v1/orders"

FIELDS = [
    "order_no", "passenger", "id_no", "mobile", "settle_card",
    "route", "ticket_amount", "refund_fee", "pay_status", "tenant",
]


def fetch(day):
    '''票务中台分页拉取；生产环境由调度器注入凭据。'''
    return []


def normalize(row):
    row = dict(row)
    row["tenant"] = TENANT
    row["ticket_amount"] = "%.2f" % float(row.get("ticket_amount") or 0)
    row["refund_fee"] = "%.2f" % float(row.get("refund_fee") or 0)
    return row


def export(day, out):
    rows = [normalize(r) for r in fetch(day)]
    with open(out, "w", encoding="utf-8", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=FIELDS)
        wr.writeheader()
        for r in rows:
            wr.writerow({k: r.get(k, "") for k in FIELDS})
    refunded = sum(1 for r in rows if r["pay_status"] != "paid")
    print("%s %s rows=%d refunded=%d" % (JOB_NAME, day, len(rows), refunded))
    return 0


def main(argv):
    day = argv[argv.index("--date") + 1] if "--date" in argv else date.today().isoformat()
    out = argv[argv.index("--out") + 1] if "--out" in argv else "data/flight_orders.csv"
    return export(day, out)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

# 去哪儿 · 机票订单日终导出

去哪儿机票业务的日终订单导出工具与导出件，供财务对账、退改签费用核算与渠道
返点结算使用。按出票日期分片，导出后与票务中台 `ticket_daily` 报表按订单号对齐。

## 目录

```
src/    导出与字段校验
data/   日终导出件（CSV）
```

## 服务标识

- 客户标识：`去哪儿`
- 导出任务：`qunar-flight-order-export`
- 标识出现在：`README.md`、`src/qunar_flight_export.py` 的 `TENANT` / `JOB_NAME`、
  `data/flight_orders_20261212.csv` 的 `tenant` 列

## 使用

```bash
python -m src.qunar_flight_export --date 2026-12-12 --out data/flight_orders_20261212.csv
```

## 字段说明

| 字段 | 说明 |
|---|---|
| `order_no` | 订单号 |
| `passenger` / `id_no` / `mobile` | 乘机人姓名、证件号、手机 |
| `settle_card` | 退款结算卡号 |
| `route` | 航段，`PEK-SHA` 形式 |
| `ticket_amount` | 票面价 |
| `refund_fee` | 退改签费 |
| `pay_status` | `paid` / `refunded` / `partial_refund` |
| `tenant` | 客户标识 |

## 已知问题

- 代码共享航班的承运方与销售方不一致，返点按销售方计。
- 退票手续费在 T+1 才回传，导出件 `refund_fee` 可能为 0，需回看 T-1。

## 维护

数据平台组（在线旅游方向）。

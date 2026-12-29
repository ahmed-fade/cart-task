| # | Title | Rule | Steps to reproduce | Expected | Actual | Severity |

|---|---|---|---|---|---|---|

| 1 | No discount at exactly 100 | R3 | cart\_total(\[{"price":100,"qty":1}]) | 90.00 | 100.00 | High |

| 2 | SAVE20 applied below 50 | R4 | cart\_total(\[{"price":49.99,"qty":1}], "SAVE20") | 54.99 | 34.99 | High |

| 3 | Coupon is case-sensitive | R5 | cart\_total(\[{"price":80,"qty":1}], "save20") | 60.00 | 80.00 | Medium |

| 4 | Unknown coupon accepted | R5 | cart\_total(\[{"price":80,"qty":1}], "SAVE10") | ValueError | 80.00 | Medium |

| 5 | Shipping charged at exactly 50 | R6 | cart\_total(\[{"price":50,"qty":1}]) | 50.00 | 55.00 | Medium |

| 6 | Empty cart charged shipping | R7 | cart\_total(\[]) | 0.00 | 5.00 | Medium |

| 7 | Invalid quantity or price accepted | R2 | cart\_total(\[{"price":10,"qty":-1}]) | ValueError | -5.00 | High |

| 8 | No discount when items add up to exactly 100 | R3 | prices 30.90, 33.30, 35.80, qty 1 each | 90.00 | 100.00 | High |


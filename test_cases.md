| ID | Rule | Input | Calculation | Expected |

|---|---|---|---|---|

| TC1 | R1, R6 | price=10, qty=2 | 20 + 5 | 25.00 |

| TC2 | R3, R6 | price=200, qty=1 | 200 - 20 + 0 | 180.00 |

| TC3 | R4, R6 | price=80, qty=1, coupon=SAVE20 | 80 - 20 + 0 | 60.00 |

| TC4 | R3, R6 | price=100, qty=1 | 100 - 10 + 0 | 90.00 |

| TC5 | R2 | price=10, qty=0 | Quantity not allowed | ValueError |

| TC6 | R7 | items=\[] | Empty cart | 0.00 |

| TC7 | R5 | price=80, qty=1, coupon=save20 | 80 - 20 + 0 | 60.00 |

| TC8 | R5 | price=80, qty=1, coupon=FREE99 | Unknown coupon | ValueError |




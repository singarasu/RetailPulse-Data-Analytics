# Payment Data Investigation

## Dataset Overview

- Total payment records: 103,886
- Total columns: 5
- Missing values: 0
- Duplicate rows: 0
- Duplicate order and payment sequence combinations: 0

## Investigation Findings

### Payment Distribution

- Credit card: 76,795
- Boleto: 19,784
- Voucher: 5,775
- Debit card: 1,529
- Not defined: 3

### Zero Payment Values

- Total zero-value records: 9
- Zero-value voucher records: 6
- Zero-value undefined payment records: 3
- Negative payment records: 0

### Additional Findings

- Orders with multiple payment records: 2,961
- Zero installment records: 2
- Both zero-installment records belong to credit card payments.

## Investigation

- Zero-value voucher entries were found in delivered and shipped orders with other payment records.
- Three undefined payment records belonged to canceled orders.
- Multiple payment records may represent split payments or voucher usage.
- The exact reason for zero installments could not be confirmed.

## Cleaning Decisions

- Zero-value voucher records will be preserved.
- Undefined payment records will be preserved and flagged for investigation.
- Zero installment records will be preserved.
- Multiple payment records will not be treated as duplicates.
- No payment records will be deleted.
- Original raw data will remain unchanged.

## Conclusion

The payment dataset was investigated for missing values, duplicates, zero-value payments, undefined payment types, and unusual installment values.

All identified issues were documented without introducing unsupported assumptions or modifying the original dataset.
processed = {}

def submit_invoice(invoice_id, amount):
    if invoice_id in processed:
        return f"拦下：发票 {invoice_id} 已经提交过"
    processed[invoice_id] = amount
    return f"通过：发票 {invoice_id}，金额 {amount} 元"
print(submit_invoice("FP001", 500))
print(submit_invoice("FP002", 1200))
print(submit_invoice("FP001", 500))
print(submit_invoice("FP001", 999))


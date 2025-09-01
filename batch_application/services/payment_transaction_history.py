import asyncio
from typing import List, Dict, Any
from db import post_data
import json

async def payment_transaction_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Processes payment_transaction data and inserts into crm.payment_transaction table.
    """
    table_name = "crm.payment_transaction"
    if not data:
        return {"error": "payment_transaction data missing"}

    try:
        res = []
        for tx in data:
            obj = {
                "id": tx.get("Id"),
                "order_date": tx.get("order_date"),
                "order_no": tx.get("order_no"),
                "admin_code": tx.get("admin_code"),
                "pay_id": tx.get("pay_id"),
                "account_id": tx.get("account_id"),
                "customer_id": tx.get("customer_id"),
                "form_id": tx.get("form_id"),
                "history_type": tx.get("history_type"),
                "payment_type": tx.get("payment_type"),
                "transaction_status": tx.get("transaction_status"),
                "payment_date": tx.get("payment_date"),
                "pay_amt": float(tx.get("pay_amt", 0)),
                "approval_req_at": tx.get("approval_req_at"),
                "req_json": json.loads(tx["req_json"]) if tx.get("req_json") else None,
                "approval_res_at": tx.get("approval_res_at"),
                "res_json": json.loads(tx["res_json"]) if tx.get("res_json") else None,
                "approval_no": tx.get("approval_no"),
                "approve_datetime": tx.get("approve_datetime"),
                "result": tx.get("result"),
                "result_msg": tx.get("result_msg"),
                "created_id": tx.get("created_id"),
                "created_at": tx.get("created_at"),
                "updated_id": tx.get("updated_id"),
                "updated_at": tx.get("updated_at"),
                "deleted_id": tx.get("deleted_id"),
                "deleted_at": tx.get("deleted_at"),
                "kiosk_pay_type_scd": tx.get("kiosk_pay_type_scd"),
            }
            res.append(obj)

        # Insert into DB
        await asyncio.gather(*[post_data(table_name, item) for item in res])

        return {"data": res}

    except Exception as e:
        return {"error": str(e)}

import asyncio
from typing import List, Dict, Any
from db import post_data

async def payment_infos_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Processes payment data and inserts into crm.x_payment table.
    """
    table_name = "crm.x_payment"
    if not data:
        return {"error": "payment data missing"}

    try:
        res = []
        for pay in data:
            obj = {
                "pay_id": pay.get("pay_id"),
                "customer_id": pay.get("customer_id"),
                "account_id": pay.get("account_id"),
                "pay_date": pay.get("pay_date"),
                "order_no": pay.get("order_no"),
                "payment_cd_id": pay.get("payment_cd_id"),
                "pay_amt": pay.get("pay_amt", 0),
                "tax_amt": pay.get("tax_amt", 0),
                "free_amt": pay.get("free_amt", 0),
                "vat_office": pay.get("VAT office", 0),   # renamed from "VAT office"
                "remark": pay.get("remark"),
                "etc_info1": pay.get("etc_info1"),
                "etc_info2": pay.get("etc_info2"),
                "etc_info3": pay.get("etc_info3"),
                "cancel_in": pay.get("cancel_in", "N"),
                "cancel_date": pay.get("cancel_date"),
                "cancel_remark": pay.get("cancel_remark"),
                "store_cd_id": pay.get("store_cd_id"),
                "sales_info_id": pay.get("sales_info_id"),
                "org_pay_id": pay.get("org_pay_id"),
                "prepay_in": pay.get("prepay_in", "N"),
                "cal_type_cd_id": pay.get("cal_type_cd_id"),
                "created_id": pay.get("created_id"),
                "created_at": pay.get("created_at"),
                "updated_id": pay.get("updated_id"),
                "updated_at": pay.get("updated_at"),
                "deleted_id": pay.get("deleted_id"),
                "deleted_at": pay.get("deleted_at"),
                "org_customer_id": pay.get("org_customer_id", 0),
                "kiosk_pay_type_scd": pay.get("kiosk_pay_type_scd"),
            }
            res.append(obj)

        # Insert all into DB
        await asyncio.gather(*[post_data(table_name, item) for item in res])

        return {"data": res}

    except Exception as e:
        return {"error": str(e)}

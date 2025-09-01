import asyncio
from typing import List, Dict, Any
from db import post_data

async def day_sum_payments_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Processes x_payment data and inserts into crm.x_payment table.
    """
    table_name = "crm.x_payment"
    if not data:
        return {"error": "x_payment data missing"}

    try:
        res = []
        for pay in data:
            obj = {
                "account_id": pay.get("account_id"),
                "pay_date": pay.get("pay_date"),  # format: YYYYMMDD or YYYY-MM-DD
                "store_cd_id": pay.get("store_cd_id"),
                "payment_cd_id": pay.get("payment_cd_id"),
                "pay_group": pay.get("pay_group"),
                "pay_amt": float(pay.get("pay_amt", 0)),  # ensure numeric
                "created_id": pay.get("created_id"),
                "created_at": pay.get("created_at"),
                "course_group_cd_id": pay.get("course_group_cd_id"),
            }
            res.append(obj)

        # Insert into DB
        await asyncio.gather(*[post_data(table_name, item) for item in res])

        return {"data": res}

    except Exception as e:
        return {"error": str(e)}

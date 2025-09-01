import asyncio
from typing import List, Dict, Any
from db import post_data

async def day_sum_greenfees_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Processes account move data and inserts into crm.account_move table.
    """
    table_name = "crm.account_move"
    if not data:
        return {"error": "account_move data missing"}

    try:
        res = []
        for move in data:
            obj = {
                "account_id": move.get("account_id"),
                "visit_date": move.get("visit_date"),   # format: YYYYMMDD or YYYY-MM-DD
                "hole_scd": move.get("hole_scd"),
                "member_cd_id": move.get("member_cd_id"),
                "green_fee_od_id": move.get("green_fee_od_id"),
                "gender_scd": move.get("gender_scd"),
                "visit_cnt": move.get("visit_cnt", 0),
                "tot_amt": move.get("tot_amt", 0),
                "net_amt": move.get("net_amt", 0),
                "vat_office": move.get("VAT_office", 0),
                "etc_office": move.get("etc_office", 0),
                "created_id": move.get("created_id"),
                "created_at": move.get("created_at"),
            }
            res.append(obj)

        # Insert into DB
        await asyncio.gather(*[post_data(table_name, item) for item in res])

        return {"data": res}

    except Exception as e:
        return {"error": str(e)}

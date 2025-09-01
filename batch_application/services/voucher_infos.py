import asyncio
from typing import List, Dict, Any
from db import post_data

async def voucher_infos_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Processes voucher_infos data and inserts into crm.x_voucher_infos table.
    """
    table_name = "crm.x_voucher_infos"
    if not data:
        return {"error": "voucher_infos data missing"}

    try:
        res = []
        for vch in data:
            obj = {
                "voucher_info_id": vch.get("voucher_info_id"),
                "account_id": vch.get("account_id"),
                "mng_no": vch.get("mng_no"),
                "use_in": vch.get("use_in", "Y"),
                "created_id": vch.get("created_id"),
                "created_at": vch.get("created_at"),
                "updated_id": vch.get("updated_id"),
                "updated_at": vch.get("updated_at"),
                "deleted_id": vch.get("deleted_id"),
                "deleted_at": vch.get("deleted_at"),
                "conv_mng_no": vch.get("conv_mng_no"),
                "dd_tran_div": vch.get("dd_tran_div"),
                "dd_total_amt_all": float(vch.get("dd_total_amt_all", 0))
            }
            res.append(obj)

        # Insert into DB
        await asyncio.gather(*[post_data(table_name, item) for item in res])

        return {"data": res}

    except Exception as e:
        return {"error": str(e)}

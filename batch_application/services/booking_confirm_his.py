import asyncio
from typing import List, Dict, Any
from db import post_data

async def bookg_confirm_his_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Inserts 'bookg_confirm_his' JSON data into crm.bookg_confirm_his table.
    """
    table_name = "crm.calemnder_event1"
    if not data:
        return {'error': 'bookg_confirm_his data missed'}

    try:
        res = []
        for item in data:
            obj = {
                "bookg_confirm_his": item.get("bookg_confirm_his"),
                "bookg_info_id": item.get("bookg_info_id"),
                "time_table_id": item.get("time_table_id"),
                "res_modify_scd": item.get("res_modify_scd"),
                "green_fee_cd_id": item.get("green_fee_cd_id"),
                "greenfee_discount_id": item.get("greenfee_discount_id"),
                "apply_greenfee_amt": item.get("apply_greenfee_amt"),
                "play_persons": item.get("play_persons"),
                "caddie_s_yn": item.get("caddie_s_yn"),
                "prepay_amt": item.get("prepay_amt"),
                "prepayments_id": item.get("prepayments_id"),
                "package_id": item.get("package_id"),
                "cancel_cd_id": item.get("cancel_cd_id"),
                "cancel_remarks": item.get("cancel_remarks"),
                "created_id": item.get("created_id"),
                "created_at": item.get("created_at"),
                "reserve_id": item.get("reserve_id"),
                "reserve_at": item.get("reserve_at")
            }
            res.append(obj)

        # Insert into DB asynchronously
        await asyncio.gather(*[post_data(table_name, item) for item in res])
        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

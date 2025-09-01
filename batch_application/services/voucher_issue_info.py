import asyncio
from typing import List, Dict, Any
from db import post_data

async def voucher_issue_infos_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Processes voucher_issue_infos data and inserts into crm.x_voucher_issue_infos table.
    """
    table_name = "crm.x_voucher_issue_infos"
    if not data:
        return {"error": "voucher_issue_infos data missing"}

    try:
        res = []
        for vch in data:
            obj = {
                "voucher_issue_info_id": vch.get("voucher_issue_info_id"),
                "voucher_info_id": vch.get("voucher_info_id"),
                "voucher_type_info_id": vch.get("voucher_type_info_id"),
                "voucher_amt_cd_id": vch.get("voucher_amt_cd_id"),
                "issue_count": vch.get("issue_count", 0),
                "from_date": vch.get("from_date"),
                "to_date": vch.get("to_date"),
                "issue_start_no": vch.get("issue_start_no"),
                "remarks": vch.get("remarks"),
                "user1": vch.get("user1"),
                "user1_tel": vch.get("user1_tel"),
                "user2": vch.get("user2"),
                "user2_tel": vch.get("user2_tel"),
                "assign_scd": vch.get("assign_scd"),
                "created_id": vch.get("created_id"),
                "created_at": vch.get("created_at"),
                "updated_id": vch.get("updated_id"),
                "updated_at": vch.get("updated_at"),
                "deleted_id": vch.get("deleted_id"),
                "deleted_at": vch.get("deleted_at"),
                "bookg_manager": vch.get("bookg_manager"),
                "bookg_manager_tel": vch.get("bookg_manager_tel"),
            }
            res.append(obj)

        # Insert into DB
        await asyncio.gather(*[post_data(table_name, item) for item in res])

        return {"data": res}

    except Exception as e:
        return {"error": str(e)}

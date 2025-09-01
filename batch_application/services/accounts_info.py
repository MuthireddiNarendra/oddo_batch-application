import asyncio
from typing import List, Dict, Any
from db import post_data

async def account_info_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Processes the input data by sending it to the database.
    """
    table_name = "crm.x_account_infos"
    if not data:
        return {'error': 'account_info data missed'}

    try:
        res = []
        for account_infos in data:
            obj = {
                "account_id": account_infos.get("account_id"),
                "Membership_in": account_infos.get("Membership_in", "N"),
                "Round_team_cd_id": account_infos.get("Round_team_cd_id", None),
                "hole_count": account_infos.get("hole_count", 18),
                "average_time": account_infos.get("average_time", 4.0),
                "transfer_fee": account_infos.get("transfer_fee", 0),
                "annual_fee": account_infos.get("annual_fee", 0),
                "club_code": account_infos.get("club_code", None),
                "remarks": account_infos.get("remarks", None),
                "created_at": account_infos.get("created_at", "2025-01-01 00:00:00")
            }
            res.append(obj)

        # Insert into DB
        await asyncio.gather(*[post_data(table_name, item) for item in res])

        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

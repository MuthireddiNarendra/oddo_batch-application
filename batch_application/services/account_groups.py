import asyncio
from typing import List, Dict, Any
from db import post_data

async def account_groups_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    print("account_groups_process_data called")
    """
    Processes the input data by sending it to the database.
    """
    table_name = "crm.res_partner_category"
    if not data:
        return {'error': 'account_groups data missed'}

    try:
        res = []
        for account_groups in data:
            obj = {
                "account_group_id": account_groups.get("account_group_id"),
                "account_group_name": account_groups.get("account_group_name"),
                "created_at": account_groups.get("created_at", "2025-01-01 00:00:00"),
                "updated_at": account_groups.get("updated_at", "2025-01-01 00:00:00"),
                "deleted_at": account_groups.get("deleted_at", None)
            }
            res.append(obj)

        # Insert into DB
        await asyncio.gather(*[post_data(table_name, item) for item in res])

        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

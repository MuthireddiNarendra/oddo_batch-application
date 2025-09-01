import asyncio
from typing import List, Dict, Any
from db import post_data

async def account_group_has_accounts_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    print("account_group_has_accounts_process_data called")
    """
    Processes the input data by sending it to the database.
    """
    table_name = "crm.res_partner_category_rel"
    if not data:
        return {'error': 'account_group_has_accounts data missed'}

    try:
        res = []
        for item in data:
            obj = {
                "account_group_id": item.get("account_group_id"),
                "account_id": item.get("account_id"),
                "created_id": item.get("created_id", "2025-01-01 00:00:00")
            }
            res.append(obj)

        # Insert into DB
        await asyncio.gather(*[post_data(table_name, item) for item in res])

        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

import asyncio
from typing import List, Dict, Any
from db import post_data

async def payment_infos_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Inserts 'payment_infos' JSON data into crm.payment_infos table.
    """
    table_name = "crm.account_move"
    if not data:
        return {'error': 'payment_infos data missed'}

    try:
        res = []
        for item in data:
            obj = {
                "sales_info_id": item.get("sales_info_id"),
                "customer_id": item.get("customer_id"),
                "account_id": item.get("account_id"),
                "sale_date": item.get("sale_date"),
                "slip_no": item.get("slip_no"),
                "sale_div_scd": item.get("sale_div_scd"),
                "store_cd_id": item.get("store_cd_id"),
                "store_table_id": item.get("store_table_id"),
                "pos_no": item.get("pos_no"),
                "person_crt": item.get("person_crt"),
                "table_clear_in": item.get("table_clear_in"),
                "gc_gubun_scd": item.get("gc_gubun_scd"),
                "created_id": item.get("created_id"),
                "created_at": item.get("created_at"),
                "updated_id": item.get("updated_id"),
                "updated_at": item.get("updated_at"),
                "deleted_id": item.get("deleted_id"),
                "deleted_at": item.get("deleted_at")
            }
            res.append(obj)

        # Insert asynchronously
        await asyncio.gather(*[post_data(table_name, item) for item in res])
        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

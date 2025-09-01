

import asyncio
from typing import List, Dict, Any
from db import post_data

async def account_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Processes the input data by sending it to the database.
    """
    table_name = "crm.res_company"
    if not data:
        return {'error': 'account data missed'}
    try:
        res = []
        for account in data:
            obj = {
            "account_id": account.get("account_id", None),
            "account_code": account.get("account_code", "ACC982"),
            "bsu_name": account.get("bsu_name", "Lee, Hall and Thomas"),
            "ceo_name": account.get("ceo_name", "Shannon Guerra"),
            "manager": account.get("manager", "Jennifer Dodson"),
            "cc_bsu_name": account.get("cc_bsu_name", "Central Office"),
            "post_no": account.get("post_no", "12345"),
            "addr": account.get("addr", "123 Main St"),
            "addr_extra": account.get("addr_extra", "Apt 4"),
            "tel": account.get("tel", "123-456-7890"),
            "fax": account.get("fax", "123-456-7891"),
            "booking_tel": account.get("booking_tel", "123-456-7892"),
            "front_tel": account.get("front_tel", "123-456-7893"),
            "game_tel": account.get("game_tel", "123-456-7894"),
            "room_tel": account.get("room_tel", "123-456-7895"),
            "business_no": account.get("business_no", "987654321"),
            "corp_no": account.get("corp_no", "123456789"),
            "business_status": account.get("business_status", "Active"),
            "business_event": account.get("business_event", "Golf Tournament"),
            "condo_in": account.get("condo_in", "Y"),
            "home_tax": account.get("home_tax", "TaxCode1"),
            "tax_area": account.get("tax_area", "Area1"),
            "tax_code": account.get("tax_code", "TC001"),
            "lang_scd": account.get("lang_scd", "EN"),
            "bsu_name_abbr": account.get("bsu_name_abbr", "G"),
            "group_in": account.get("group_in", "GroupA"),
            "use_in": account.get("use_in", "Y"),
            "created_id": account.get("created_id", "admin1"),
            "created_at": account.get("created_at", "2025-01-28T10:23:03"),
            "updated_id": account.get("updated_id", "admin1"),
            "updated_at": account.get("updated_at", "2025-03-21T22:37:47"),
            "deleted_id": account.get("deleted_id", None),
            "deleted_at": account.get("deleted_at", None),
            "sort_order": account.get("sort_order", 1),
            "co_area": account.get("co_area", "Area2")
        }
            res.append(obj)
        await asyncio.gather(*[post_data(table_name, item) for item in res])
        return {'data': res}
    except Exception as e:
        return {'error': str(e)}

import asyncio
from typing import List, Dict, Any
from db import post_data

async def res_users_process_data(data: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    """
    Inserts admin_login_his and admin_privacy_his JSON data into crm.res_users table.
    """
    table_name = "crm.res_users"
    if not data:
        return {'error': 'res_users data missed'}

    try:
        res = []

        # 1️⃣ Admin Login History
        for item in data.get("admin_login_his", []):
            obj = {
                "admins_login_his": item.get("admins_login_his"),
                "admin_code": item.get("admin_code"),
                "account_id": item.get("account_id"),
                "access_ip": item.get("access_ip"),
                "login_at": item.get("login_at"),
                "logout_at": item.get("logout_at"),
                "created_id": item.get("created_id"),
                "created_at": item.get("created_at"),
                "updated_id": item.get("updated_id"),
                "updated_at": item.get("updated_at"),
                "deleted_id": item.get("deleted_id"),
                "deleted_at": item.get("deleted_at")
            }
            res.append(obj)

        # 2️⃣ Admin Privacy History
        for item in data.get("admin_privacy_his", []):
            obj = {
                "admin_privacy_his_id": item.get("admin_privacy_his_id"),
                "person_code": item.get("person_code"),
                "admin_code": item.get("admin_code"),
                "modify_scd": item.get("modify_scd"),
                "before_value": item.get("before_value"),
                "after_value": item.get("after_value"),
                "program_group_code": item.get("program_group_code"),
                "client_ip": item.get("client_ip"),
                "account_id": item.get("account_id"),
                "process_cnt": item.get("process_cnt"),
                "created_at": item.get("created_at")
            }
            res.append(obj)

        # Insert all records asynchronously
        await asyncio.gather(*[post_data(table_name, row) for row in res])
        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

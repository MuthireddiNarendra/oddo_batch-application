import asyncio
from typing import List, Dict, Any
from db import post_data

async def api_log_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Inserts 'api_log' JSON data into crm.api_log table.
    """
    table_name = "crm.x_api_log"
    if not data:
        return {'error': 'api_log data missed'}

    try:
        res = []
        for item in data:
            obj = {
                "api_log_id": item.get("api_log_id"),
                "url": item.get("url"),
                "request": item.get("request"),
                "response": item.get("response"),
                "response_time": item.get("response_time"),
                "client_ip": item.get("client_ip"),
                "created_at": item.get("created_at")
            }
            res.append(obj)

        # Insert into DB asynchronously
        await asyncio.gather(*[post_data(table_name, item) for item in res])
        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

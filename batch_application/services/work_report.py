import asyncio
from typing import List, Dict, Any
from db import post_data

async def x_work_report_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Inserts 'x_work_report' JSON data into crm.x_work_report table.
    """
    table_name = "crm.x_work_report"
    if not data:
        return {'error': 'x_work_report data missed'}

    try:
        res = []
        for item in data:
            obj = {
                "work_report_id": item.get("work_report_id"),
                "account_id": item.get("account_id"),
                # Convert YYYYMMDD -> YYYY-MM-DD if needed
                "report_date": (
                    item.get("report_date")[:4] + "-" +
                    item.get("report_date")[4:6] + "-" +
                    item.get("report_date")[6:]
                    if item.get("report_date") else None
                ),
                "job_scd": item.get("job_scd"),
                "attendance_report": item.get("attendance_report"),
                "done_task": item.get("done_task"),
                "plan_task": item.get("plan_task"),
                "created_id": item.get("created_id"),
                "created_at": item.get("created_at"),
                "updated_id": item.get("updated_id"),
                "updated_at": item.get("updated_at")
            }
            res.append(obj)

        # Insert all records concurrently
        await asyncio.gather(*[post_data(table_name, item) for item in res])
        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

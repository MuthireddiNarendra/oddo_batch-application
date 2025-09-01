import asyncio
from typing import List, Dict, Any
from db import post_data  # your existing DB async insert function

async def weather_details_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Inserts weather details into crm.x_weather_details table.
    """
    table_name = "crm.x_weather_details"

    if not data:
        return {'error': 'weather_detail data missed'}

    try:
        res = []
        for weather in data:
            obj = {
                "weather_detail_id": weather.get("weather_detail_id"),
                "work_calendar_id": weather.get("work_calendar_id"),
                "temp_avg": weather.get("temp_avg"),
                "moist_high": weather.get("moist_high"),
                "moist_low": weather.get("moist_low"),
                "moist_avg": weather.get("moist_avg"),
                "temp_feel": weather.get("temp_feel"),
                "rainfall": weather.get("rainfall"),
                "snowfall": weather.get("snowfall"),
                "remarks": weather.get("remarks"),
                "created_id": weather.get("created_id"),
                "created_at": weather.get("created_at"),
                "updated_id": weather.get("updated_id"),
                "updated_at": weather.get("updated_at"),
                "deleted_id": weather.get("deleted_id"),
                "deleted_at": weather.get("deleted_at"),
                "green_speed": weather.get("green_speed"),
            }
            res.append(obj)

        # Insert into DB asynchronously
        await asyncio.gather(*[post_data(table_name, item) for item in res])

        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

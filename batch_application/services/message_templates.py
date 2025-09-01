import asyncio
from typing import List, Dict, Any
from db import post_data

async def mail_template_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Inserts 'mail_template' JSON data into crm.mail_template table.
    """
    table_name = "crm.mail_template"
    if not data:
        return {'error': 'mail_template data missed'}

    try:
        res = []
        for tmpl in data:
            obj = {
                "message_template_id": tmpl.get("message_template_id"),
                "account_id": tmpl.get("account_id"),
                "msg_code": tmpl.get("msg_code"),
                "template_code": tmpl.get("template_code"),
                "job_cd": tmpl.get("job_cd"),
                "message_template_name": tmpl.get("message_template_name"),
                "msg_class": tmpl.get("msg_class"),
                "msg_type_scd": tmpl.get("msg_type_scd"),
                "use_in": tmpl.get("use_in"),
                "from_number": tmpl.get("from_number"),
                "template_contents": tmpl.get("template_contents"),
                "created_at": tmpl.get("created_at"),
                "updated_at": tmpl.get("updated_at"),
                "deleted_at": tmpl.get("deleted_at"),
                "sender_type": tmpl.get("sender_type")
            }
            res.append(obj)

        # Insert into DB asynchronously
        await asyncio.gather(*[post_data(table_name, item) for item in res])
        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

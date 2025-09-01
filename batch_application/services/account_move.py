import asyncio
from typing import List, Dict, Any
from db import post_data  # your DB insert helper

async def account_move_process_data(data: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    """
    Inserts unified data from sales_infos, day_sum_greenfees, and day_sum_sale_teams
    into crm.account_name table.
    """
    table_name = "crm.account_name"
    if not data:
        return {'error': 'account_name data missed'}

    try:
        res = []

        # 1️⃣ sales_infos
        for item in data.get("sales_infos", []):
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

        # 2️⃣ day_sum_greenfees
        for item in data.get("day_sum_greenfees", []):
            obj = {
                "account_id": item.get("account_id"),
                "visit_date": item.get("visit_date"),
                "hole_scd": item.get("hole_scd"),
                "member_cd_id": item.get("member_cd_id"),
                "green_fee_od_id": item.get("green_fee_od_id"),
                "gender_scd": item.get("gender_scd"),
                "visit_cnt": item.get("visit_cnt"),
                "tot_amt": item.get("tot_amt"),
                "net_amt": item.get("net_amt"),
                "vat_office": item.get("VAT_office"),
                "etc_office": item.get("etc_office"),
                "created_id": item.get("created_id"),
                "created_at": item.get("created_at")
            }
            res.append(obj)

        # 3️⃣ day_sum_sale_teams
        for item in data.get("day_sum_sale_teams", []):
            obj = {
                "account_id": item.get("account_id"),
                "visit_date": item.get("visit_date"),
                "visit_team_id": item.get("visit_team_id"),
                "store_cd_id": item.get("store_cd_id"),
                "tot_amt": item.get("tot_amt"),
                "net_amt": item.get("net_amt"),
                "vat_office": item.get("vat_office"),
                "etc_office": item.get("etc_office"),
                "course_group_cd_id": item.get("course_group_cd_id"),
                "created_id": item.get("created_id"),
                "created_at": item.get("created_at")
            }
            res.append(obj)

        # Insert all records asynchronously
        await asyncio.gather(*[post_data(table_name, row) for row in res])
        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

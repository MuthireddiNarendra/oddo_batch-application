import asyncio
from typing import List, Dict, Any
from db import post_data

async def calendar_event_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Inserts 'calendar_event' JSON data into crm.calendar_event table.
    """
    table_name = "crm.calendar_event"
    if not data:
        return {'error': 'calendar_event data missed'}

    try:
        res = []
        for event in data:
            obj = {
                # Common references
                "account_id": event.get("account_id"),
                "bookg_info_id": event.get("bookg_info_id"),
                "bookg_info_his_id": event.get("bookg_info_his_id"),
                "bookg_confirm_his_id": event.get("bookg_confirm_his_id"),
                "time_table_id": event.get("time_table_id"),
                "visit_team_id": event.get("visit_team_id"),

                # Booking info
                "bookg_type_scd": event.get("bookg_type_scd"),
                "bookg_state_scd": event.get("bookg_state_scd"),
                "main_yn": event.get("main_yn"),
                "bookg_name": event.get("bookg_name"),
                "person_code": event.get("person_code"),
                "member_cd_id": event.get("member_cd_id"),
                "member_no": event.get("member_no"),
                "bookg_no": event.get("bookg_no"),
                "contact_name": event.get("contact_name"),
                "contact_mobile_phone": event.get("contact_mobile_phone"),
                "contact_mobile_index": event.get("contact_mobile_index"),
                "add_mobile_phone": event.get("add_mobile_phone"),
                "bookg_kind_scd": event.get("bookg_kind_scd"),
                "chnl_cd_id": event.get("chnl_cd_id"),
                "chnl_detail": event.get("chnl_detail"),
                "play_team_cnt": event.get("play_team_cnt"),
                "play_player_cnt": event.get("play_player_cnt"),
                "group_id": event.get("group_id"),
                "reg_path_cd_id": event.get("reg_path_cd_id"),
                "vendor_id": event.get("vendor_id"),
                "remark": event.get("remark"),
                "org_bookg_info_id": event.get("org_bookg_info_id"),
                "sms1_yn": event.get("sms1_yn"),
                "sms2_yn": event.get("sms2_yn"),
                "pkg_bookg_info_id": event.get("pkg_bookg_info_id"),

                # Booking history
                "table_nm": event.get("table_nm"),
                "table_pk": event.get("table_pk"),
                "field": event.get("field"),
                "modify_scd": event.get("modify_scd"),
                "before_value": event.get("before_value"),
                "after_value": event.get("after_value"),

                # Confirm history
                "res_modify_scd": event.get("res_modify_scd"),
                "green_fee_cd_id": event.get("green_fee_cd_id"),
                "greenfee_discount_id": event.get("greenfee_discount_id"),
                "apply_greenfee_amt": event.get("apply_greenfee_amt"),
                "play_persons": event.get("play_persons"),
                "caddie_s_yn": event.get("caddie_s_yn"),
                "prepay_amt": event.get("prepay_amt"),
                "prepayments_id": event.get("prepayments_id"),
                "package_id": event.get("package_id"),
                "cancel_cd_id": event.get("cancel_cd_id"),
                "cancel_remarks": event.get("cancel_remarks"),
                "reserve_id": event.get("reserve_id"),
                "reserve_at": event.get("reserve_at"),

                # Day summary reserves
                "bookg_date": event.get("bookg_date"),
                "hole_scd": event.get("hole_scd"),
                "tot_cnt": event.get("tot_cnt"),
                "bookg_cnt": event.get("bookg_cnt"),

                # Time table
                "work_calendar_id": event.get("work_calendar_id"),
                "bookg_time": event.get("bookg_time"),
                "course_cd_id": event.get("course_cd_id"),
                "time_part_scd": event.get("time_part_scd"),
                "flag_scd": event.get("flag_scd"),
                "round_scd": event.get("round_scd"),
                "time_scd": event.get("time_scd"),
                "my_person": event.get("my_person"),
                "caddie_s_scd": event.get("caddie_s_scd"),
                "prepay_time_in": event.get("prepay_time_in"),
                "member_time_in": event.get("member_time_in"),
                "green_fee_cd_id_2": event.get("green_fee_cd_id_2"),
                "green_fee_cd_id_3": event.get("green_fee_cd_id_3"),
                "green_fee_discount_id": event.get("green_fee_discount_id"),
                "course_cd_id_start": event.get("course_cd_id_start"),
                "hole_scd_start": event.get("hole_scd_start"),
                "start_seq": event.get("start_seq"),
                "time_remark": event.get("time_remark"),
                "reserving_id": event.get("reserving_id"),
                "reserving_at": event.get("reserving_at"),
                "time_base_amt_id": event.get("time_base_amt_id"),
                "time_base_amt_id_old": event.get("time_base_amt_id_old"),

                # Day sum visit teams
                "visit_date": event.get("visit_date"),
                "start_time": event.get("start_time"),
                "nomember_cnt": event.get("nomember_cnt"),
                "member_cnt": event.get("member_cnt"),

                # Audit fields
                "created_id": event.get("created_id"),
                "created_at": event.get("created_at"),
                "updated_id": event.get("updated_id"),
                "updated_at": event.get("updated_at"),
                "deleted_id": event.get("deleted_id"),
                "deleted_at": event.get("deleted_at")
            }
            res.append(obj)

        # Insert into DB asynchronously
        await asyncio.gather(*[post_data(table_name, item) for item in res])
        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

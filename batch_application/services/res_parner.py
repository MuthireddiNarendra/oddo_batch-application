import asyncio
from typing import List, Dict, Any
from db import post_data  # your existing DB helper

async def res_partner_process_data(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Inserts JSON data from 'persons' and 'visit_customers' into crm.res_partner table.
    Includes all fields from both sources.
    """
    table_name = "crm.res_partner"
    if not data:
        return {'error': 'res_partner data missed'}

    try:
        res = []
        for item in data:
            obj = {
                # Visit customers
                "customer_id": item.get("customer_id"),
                "visit_team_id": item.get("visit_team_id"),
                "bookg_info_id": item.get("bookg_info_id"),
                "visit_date": item.get("visit_date"),
                "visit_name": item.get("visit_name"),
                "person_code": item.get("person_code"),
                "member_cd_id": item.get("member_cd_id"),
                "member_no": item.get("member_no"),
                "visit_seq": item.get("visit_seq"),
                "locker_no": item.get("locker_no"),
                "gender_scd": item.get("gender_scd"),
                "hole_scd": item.get("hole_scd"),
                "chkin_method_scd": item.get("chkin_method_scd"),
                "visit_state_scd": item.get("visit_state_scd"),
                "green_fee_cd_id": item.get("green_fee_cd_id"),
                "discount_class_cd_id": item.get("discount_class_cd_id"),
                "area_cd_id": item.get("area_cd_id"),
                "mobile_phone": item.get("mobile_phone"),
                "mobile_index": item.get("mobile_index"),
                "join_group": item.get("join_group"),
                "checkout_at": item.get("checkout_at"),
                "greenfee_discount_id": item.get("greenfee_discount_id"),
                "locker_ord": item.get("locker_ord"),
                "coupon_issue_code": item.get("coupon_issue_code"),
                "nation_scd": item.get("nation_scd"),
                "rounding_inf_agreement": item.get("rounding_inf_agreement"),
                "org_greenfee_amt": item.get("org_greenfee_amt"),
                "discount_amt": item.get("discount_amt"),
                "discount_remark": item.get("discount_remark"),
                "greenfee_county": item.get("greenfee_county"),
                "issue_coupon_id": item.get("issue_coupon_id"),
                "cart_discount_amt": item.get("cart_discount_amt"),
                "coupon_discount_amt": item.get("coupon_discount_amt"),
                "spc_in": item.get("spc_in"),

                # Persons
                "member_name": item.get("member_name"),
                "name_eng": item.get("name_eng"),
                "name_chn": item.get("name_chn"),
                "file_id": item.get("file_id"),
                "lunar_in": item.get("lunar_in"),
                "birth_date": item.get("birth_date"),
                "gender_scd_person": item.get("gender_scd"),
                "nation_scd_person": item.get("nation_scd"),
                "nick_name": item.get("nick_name"),
                "email": item.get("email"),
                "reg_path_scd": item.get("reg_path_scd"),
                "reg_date": item.get("reg_date"),
                "person_agree_in": item.get("person_agree_in"),
                "person_agree_date": item.get("person_agree_date"),
                "marketing_agree_in": item.get("marketing_agree_in"),
                "marketing_agree_date": item.get("marketing_agree_date"),
                "marketing_mobile_in": item.get("marketing_mobile_in"),
                "marketing_email_in": item.get("marketing_email_in"),
                "home_tel": item.get("home_tel"),
                "home_zip_code": item.get("home_zip_code"),
                "home_addr": item.get("home_addr"),
                "home_addr_detail": item.get("home_addr_detail"),
                "company_tel": item.get("company_tel"),
                "company_zip_code": item.get("company_zip_code"),
                "company_addr": item.get("company_addr"),
                "company_addr_detail": item.get("company_addr_detail"),
                "company_name": item.get("company_name"),
                "work_level": item.get("work_level"),
                "fax": item.get("fax"),
                "post_scd": item.get("post_scd"),
                "manager": item.get("manager"),
                "manager_tel": item.get("manager_tel"),
                "manager_email": item.get("manager_email"),
                "person_group_scd": item.get("person_group_scd"),
                "state_scd": item.get("state_scd"),
                "ms_num": item.get("ms_num"),
                "conn_gz_no": item.get("conn_gz_no"),
                "remark": item.get("remark"),
                "marketing_sms_in": item.get("marketing_sms_in"),
                "biometrics_agree_in": item.get("biometrics_agree_in"),
                "biometrics_agree_date": item.get("biometrics_agree_date"),

                # Audit fields
                "account_id": item.get("account_id"),
                "created_id": item.get("created_id"),
                "created_at": item.get("created_at"),
                "updated_id": item.get("updated_id"),
                "updated_at": item.get("updated_at"),
                "deleted_id": item.get("deleted_id"),
                "deleted_at": item.get("deleted_at"),
            }
            res.append(obj)

        # Insert all rows asynchronously
        await asyncio.gather(*[post_data(table_name, row) for row in res])
        return {'data': res}

    except Exception as e:
        return {'error': str(e)}

import asyncio
from typing import List, Dict, Any
from services.account import account_process_data
from services.accounts_info import account_info_process_data
from services.account_groups import account_groups_data
from services.account_groups_has_accounts import account_group_has_accounts_process_data
from services.message_templates import mail_template_process_data
from services.api_logs import api_log_process_data
from services.payment_infos import payment_infos_process_data
from services.day_sum_payments import day_sum_payments_process_data
from services.payment_transaction_history import payment_transaction_process_data
from services.voucher_infos import voucher_infos_process_data
from services.voucher_issue_info import voucher_issue_infos_process_data
from services.work_report import x_work_report_process_data
from services.res_users import res_users_process_data
from services.weather_details import weather_details_process_data
from services.calendar_event import calendar_event_process_data
from services.res_parner import res_partner_process_data
from services.account_move import account_move_process_data

async def process_data(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    print("process_data called")
    """
    Processes the input data by sending it to the database.
    """
    tasks = []
    tasks.append(account_process_data(data['accounts']))
    print("Account data processed")

    tasks.append(account_info_process_data(data['account_infos']))
    print("Account Info data processed")

    
    tasks.append(account_groups_data(data['account_groups']))
    print("account groups processed")

    tasks.append(account_group_has_accounts_process_data(data['account_group_has_accounts']))
    print("account group has accounts processed")

    tasks.append(mail_template_process_data(data['message_templates']))
    print("message templates data processed")

    tasks.append(api_log_process_data(data['api_log']))
    print("api_log data processed")

    tasks.append(payment_infos_process_data(data['payment_infos']))
    print("payment_infos data processed")

    tasks.append(day_sum_payments_process_data(data['day_sum_payments']))
    print("day_sum_payments data processed")

    tasks.append(payment_transaction_process_data(data['payment_transaction_history']))
    print("payment_transaction_process_data")

    tasks.append(voucher_infos_process_data( data['voucher_infos']))
    print("voucher_infos_process_data data processed")
    

    tasks.append(voucher_issue_infos_process_data(data['voucher_issue_infos']))
    print("voucher_issue_infos_process_data")
    
    tasks.append(x_work_report_process_data(data['work_report']))
    print("work_report data processed")

   
    
    if "admin_privacy_his" in data:
        tasks.append(res_users_process_data(data["admin_privacy_his"]))
        print("admin_privacy_his data processed")
    
    if "admin_login_his" in data:
        tasks.append(res_users_process_data(data["admin_login_his"]))
        print("admin_login_his data processed")
  

    if "bookg_infos" in data:
        tasks.append(calendar_event_process_data(data["bookg_infos"]))
        print("bookg_infos data processed")

    if "bookg_info_his" in data:
        tasks.append(calendar_event_process_data(data["bookg_info_his"]))
        print("bookg_info_his data processed")

    if "bookg_confirm_his" in data:
        tasks.append(calendar_event_process_data(data["bookg_confirm_his"]))
        print("bookg_confirm_his data processed")

    if "day_sum_reserves" in data:
        tasks.append(calendar_event_process_data(data["day_sum_reserves"]))
        print("day_sum_reserves data processed")

    if "time_tables" in data:
        tasks.append(calendar_event_process_data(data["time_tables"]))
        print("time_tables data processed")

    if "day_sum_visit_teams" in data:
        tasks.append(calendar_event_process_data(data["day_sum_visit_teams"]))
        print("day_sum_visit_teams data processed")
    if "persons" in data:
        tasks.append(res_partner_process_data(data["persons"]))
        print("persons data processed")

    if "visit_customers" in data:
        tasks.append(res_partner_process_data(data["visit_customers"]))
        print("visit_customers data processed")
    if "sales_infos" in data:
        tasks.append(account_move_process_data(data["sales_infos"]))
        print("sales_infos data processed")
    if "day_sum_greenfees" in data:
        tasks.append(account_move_process_data(data["day_sum_greenfees"]))
        print("day_sum_greenfees data processed")
    if "day_sum_sale_teams" in data:
        tasks.append(account_move_process_data(data["day_sum_sale_teams"]))
        print("day_sum_sale_teams data processed")
    tasks.append(weather_details_process_data(data["weather_details"]))
    print("weather_details data processed")
    
    return await asyncio.gather(*tasks)
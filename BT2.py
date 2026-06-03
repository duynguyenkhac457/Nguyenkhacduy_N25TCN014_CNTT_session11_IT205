employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]
employee_name = employee["full_name"]

employee["status"] = "official"
employee["base_salary"] = 15000000

print("Mã nhân viên:", employee_id)
print("Họ và tên nhân viên:", employee_name)
print("Thông tin nhân viên sau xử lý:")
print(employee)
"""employee_id = 1001
employee_name = "Amit"
salary = 85000.75
is_active = True

print(f"Employee id : {employee_id}, Type :  {type(employee_id)}")
print(f"Employee name : {employee_name}, Type : {type(employee_name)}")
print(f"Salary : {salary}, Type : {type(salary)}")
print(f"Active  : is_active, type : {type(is_active)}")

total_records = "2500"
failed_records = "25"


total_records = int(total_records)
failed_records = int(failed_records)
successful_records = total_records - failed_records
print(f"total records : {total_records}, type : {type(total_records)}")
print(f"failed records : {failed_records}, type : {type(failed_records)}")
print(f"successful records : {successful_records}, type : {type(successful_records)}")
failure_percentage = (failed_records / total_records) * 100
print(
    f"failure percentage : {failure_percentage:.2f}%, type : {type(failure_percentage)}"
)"""

source_count = "10000"
target_count = "9850"

print(f"source count : {source_count}, type : {type(source_count)}")
print(f"target count : {target_count}, type : {type(target_count)}")

source_count = int(source_count)
target_count = int(target_count)

print(f"After conversion source count : {source_count}, type : {type(source_count)}")
print(f"After conversion target count : {target_count}, type : {type(target_count)}")

difference_source_to_target = source_count - target_count

print(
    f"Difference : {difference_source_to_target}, type : {type(difference_source_to_target)}"
)

counts_match = source_count == target_count

print(f"Counts match : {counts_match}")

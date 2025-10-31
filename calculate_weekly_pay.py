# calculate weekly pay

def calculate_weekly_pay(hours):
    
    less = 12
    more = 18
    if hours <= 35:
        total = hours*less
        print(f"Worked less than 35 hrs: pay = £{total}")
    elif hours > 35:
        regular = 35 * less
        overtime_hours = hours - 35
        overtime_pay = overtime_hours * more
        total = regular + overtime_pay
        print(f"Worked more than 35 hours with {overtime_hours}hrs overtime")
        print(f"- First 35 hour: 35 * £{less} = £{regular}")
        print(f"- Overtime: {overtime_hours} * {more} = £{overtime_pay}")
        print(f"- Total = {regular} + {overtime_pay} = £{total}")
    return total

hours = int(input("Enter the number of hours worked in a week: "))

calculate_weekly_pay(hours)
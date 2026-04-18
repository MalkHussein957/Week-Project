def greet_student(name):
    return f"Welcome, {name}!"

def  calculate_fee(base_fee, extra_fee):
    return base_fee, extra_fee


def check_discount(score):
    return score>=80


def calculate_final_fee(total_fee, discount):
    if discount:
        discount =total_fee * 0.2
        return total_fee - discount
    else:
        return total_fee

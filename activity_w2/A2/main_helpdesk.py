import helpdesk_tools


while True :
    name = input("Enter name: ")
    score = float(input("Enter score: "))
    base_fee = float(input("Enter base fee: "))
    extra_fee = float(input("Enter extra fee: "))

    greeting = helpdesk_tools.greet_student(name)


    total = helpdesk_tools.calculate_fee(base_fee,extra_fee)

    discount = helpdesk_tools.check_discount(score)

    final_fee = helpdesk_tools.calculate_final_fee(total, discount)

    print(greeting)
    print("Total Fee:", total)
    print("Discount:", discount)
    print("Final Fee:", int(final_fee))

    repeat = input("Do you want to continue? ")
    if repeat.lower() == "no":
        break



# def register(user_name, password):
#     # fixed data
#     user_name = "monmanith"
#     password = "12345"
def log_in(user_name, password):
    input_user_name = input("Input username:")
    input_password = input("Input password:")
    if input_user_name == user_name and input_password == password:
        print("You log In successful!")
    else :
        print("You log In Unsuccessful!")
user_choice = None
while user_choice != 3:
    print("<===== Market =====>")
    print("1.Admin")
    print("2.Place Order")
    print("3.Extit")
    user_choice = int(input("Enter your choice:"))
    match user_choice:
        case 1:
            print("<===== Admin =====>")
            log_in(user_name="monmanith", password="12345")
        case 2: 
            print("<===== Place Order =====>")
        case 3:
            break
        
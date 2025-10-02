from faker import Faker

Sainz = Faker()

for i in range(10):
    print(Sainz.name(), Sainz.date_of_birth(), Sainz.address(), Sainz.credit_card_number(), Sainz.credit_card_expire(), Sainz.credit_card_security_code())
    print( Sainz.credit_card_number(), Sainz.credit_card_expire(), Sainz.credit_card_security_code())
    print(Sainz.color(), Sainz.phone_number(), Sainz.passport_gender())
    print("         ")


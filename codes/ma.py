balance=5000
while True:
    amount=int(input())
    if amount==0:
        break
    elif amount<balance and amount!=0:
        balance=balance-amount
    else:
        print("غير كافي")
def apply_discount(price ,discount):
    if not isinstance(price, (int , float)):
        return ('The price should be a number')

    elif not isinstance(discount, (int ,float)):
        return('The discount should be a number')
    elif price <= 0 :
        print('The price should be greater than 0')
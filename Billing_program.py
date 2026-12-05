# can use this program for general billing

def total(price, Def_GST = 18, Def_Discount = 0, Def_Other_Charges = 0, Def_Special_offer = 0):
    Def_GST,Def_Discount,Def_Special_offer = Def_GST/100, Def_Discount/100, Def_Special_offer/100
    total_bill = price * (1+Def_GST) * (1-Def_Discount) * (1 - Def_Special_offer ) + Def_Other_Charges
    return total_bill

def bill_generate():
    price = int(input("Enter the price of the Product / Services : "))
    GST_rate = int(input("Enter the GST applied in % : "))
    discount = int(input("Enter the Discount applied in % (Enter 0 if none) : "))
    other_charges = int(input("Enter other applied charges (if none then 0) : "))
    special_offer = int(input("Enter the special offer discount in % (if none then 0) : "))
    Bill = total(price,GST_rate,discount,other_charges,special_offer)
    print("Totall Bill: ",Bill)

bill_generate()
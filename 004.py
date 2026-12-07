
# function overloading example

def bill(qty,rate,gst=0):
    if gst==0:
        print(qty*rate)
    else :
        gst_amount = (qty*rate*gst)/100;
        total_amount = qty*rate + gst_amount
        print(total_amount)

bill(5,150)
bill(5,140,15)

"""
750
805.0

"""
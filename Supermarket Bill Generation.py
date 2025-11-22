from datetime import datetime
name=input("Enter the name:")
#Lists of items
lists='''
Rice   Rs 20/kg
Sugar  Rs 30/kg
Salt   Rs 20/kg
Oil    Rs 80/liter
Panner Rs 110/kg
Maggi  Rs 50/kg
Boost  Rs 90/each
Cola   Rs 85/each
'''
#declaration
price=0
pricelist=[]
totalprice=0
Finalfinalprice=0
ilist=[]
qlist=[]
plist=[]
#Rates for it
items={'rice':20,'sugar':30,'salt':20,'oil':80,'panner':110,'mmaggi':50,'boost':90,'cola':85}
option=int(input("For list of items press 1:"))
if option==1:
    print(lists)
for i in range(len(items)):
    inp1=int(input("If you want to buy press 1 or 2 for exit:"))
    if inp1==2:
        break
    if inp1==1:
        item=input("Enter your items:")
        quantity=int(input("Enter quantity:"))
        if item in items.keys():
            price=quantity*(items[item])
            pricelist.append((item,quantity,items,price))
            totalprice+=price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
            gst=(totalprice*5)/100
            finalamount=gst+totalprice
        else:
            print("Sorry you entered item is not available")
    else:
        print("You entered wrong number")
    inp=input("can i bill the items yes or no:")
    if inp=='yes':
        pass
        if finalamount!=0:
            print(25*"=","Vasuma Scupermarket",25*"=")
            print(28*" ","Bapatla")
            print("Name:",name,30*" ","Date:",datetime.now())
            print(75*"-")
            print("S.no",8*" ",'Items',8*" ",'Quantity',8*" ","Price")
            for i in range(len(pricelist)):
                print(i,8*' ',2*' ',ilist[i],12*' ',qlist[i],14*' ',plist[i])
            print(75*"-")
            print(50*" ",'TotalAmount:','Rs',totalprice)
            print('Gst amount:',50*" ",'Rs',gst)
            print(75*"-")
            print(50*" ",'FinalAmount:','Rs',finalamount)
            print(75*"-")   
            print(50*" ","Thank You for visiting")
            print(75*"-")   
        
            

            






# # # ditet = ['E hene', 'e marte', 'e merkure', 'e enjte', 'e premte', 'e shtune', 'e diele']

# # # for i in ditet:
# # #     if i == "e shtune" or i == "e diele":
# # #         print('vikend')
# # #         continue
# # #     print(i)




# # # numri = 8
# # # nrinputi = int(input("Shënoni një numër nga 1 deri në 10: "))

# # # while numri != nrinputi:
# # #     print("Nuk keni qëlluar numrin e saktë.")
# # #     nrinputi = int(input("Provoni përsëri me një numër tjetër: "))

# # # print("Urime! Keni qëlluar numrin e saktë, i cili është numri:", numri)





# # # #y = int(input("Shënoni një numër nga 1 deri në 10: "))
# # # #while(y % 2 != 0):
# # #     print("numri i pasakt")
# # #     y=int(input("shenoni nje numer tjeter"))
# # #     print("numri eshte tek programi perfundoi")



# # # #detyra

# # # x=int(input("Shënoni një numër,per te ndalur shenoni nje numer negativ "))
# # # while(x>0):
# # #     print("provoni perseri")
# # #     x=int(input("Shënoni një numër,per te ndalur shenoni nje numer negativ "))
# # #     print("programi ndaloi,keni shenuar nje numer negativ8""")


# # while True:
# #     ab = int(input("Shënoni një numër: "))
# #     if ab >= 0:
# #         print("Provoni përsëri.")
# #     else:
# #         print("Programi përfundoi. Ju keni shënuar një numër negativ.")
# #         break





# `piket = 0

# while True:
#     shenja = input("Shënoni shenjën '+' ose '-', për të ndalur programin shkruani 'stop': ")
    
#     if shenja == "+":
#         piket += 1
#         print(f"Pikët: {piket}")
    
#     elif shenja == "-":
#         print(f"Pikët: {piket}")
    
#     elif shenja.lower() == "stop":
#         print(f"Programi u ndal. Ju keni fituar {piket} pikë.")
#         break
    
#     else:
#         print("Ju lutem shkruani vetëm '+', '-' ose 'stop'.")

# while True:
#     c = int(input("Shenoni nje numer nga 0 deri ne 99: "))
    
#     if (c % 2 == 0 and c >= 0 and c < 10):
#         print("Numri eshte qift dhe njeshifror")
        
#     elif (c % 2 == 1 and c >= 0 and c < 10):
#         print("Numri eshte tek dhe njeshifror")
        
#     elif (c % 2 == 0 and c >= 10 and c < 100):
#         print("Numri eshte qift dhe dyshifror")
        
#     elif (c % 2 == 1 and c >= 10 and c < 100):
#         print("Numri eshte tek dhe dyshifror")
        
#     elif (c > 100):
#         print("Programi perfundoi")
#         break



# while True:
#     numri = int(input("shenoni nje numer per  tabelen e shumnezimit ,shenoni 0 per ta ndalur programin"))
#     if( numri > 0):
#         for i in range(1,11,1):
#             prodhimi = numri * i
#             print(f"{numri} * {i} = {prodhimi}")
#     elif(numri ==0):
#         print("programi perfundoi")
#         break
#     else:
#         print("nuk mund te  ndertohet tabele shumezimit me numnra  negativ")



#funksionet -functions

#def a():#funksiioni pa parametra me print
#     print("hello python")
# a()

# def b():#funksioni pa parametra me return
#     return("hello python with return")
# print(b())


# def c():
#     return(4*4)
# prodhimi  = c() * 8 #rezultati i return funksionit mund te riperdoret
# print(prodhimi)


# def d (a,b):#funksioni me parametra
#     prodhimi = a *b
#     print(prodhimi)
# d(5,3)

# def e(a,b=6):
#     return a+b
# print(e(20))#rezultati 26
# print (e(20,45))#rezultati 65

def f(a):
    shuma= sum (a)
    return shuma
print(f([10,12,28,43]))#vlera e parametrit a esht tipi i te dhenave si list









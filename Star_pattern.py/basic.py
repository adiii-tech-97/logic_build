# Pattern Printing

#==========Square==========
# Q.1)                                                  # * * * * *
# for i in range(1,6):                                  # * * * * * 
#     for j in range(5):                                # * * * * *
#         print("*",end=" ")                            # * * * * *
#     print()                                           # * * * * *


#Q.2)                                                   # 0 1 2 3 4
# for i in range(1,6):                                  # 0 1 2 3 4
#     for j in range(5):                                # 0 1 2 3 4
#         print(j,end=" ")                              # 0 1 2 3 4
#     print()                                           # 0 1 2 3 4

#Q.3)                                                 
# for i in range(0,4):                                  # 0 0 0 0
#     for j in range(4):                                # 1 1 1 1
#         print(i,end=" ")                              # 2 2 2 2
#     print()                                           # 3 3 3 3 

#Q.4)
# for i in range(1,5):
#     for j in range(4):                                # 1 0 1 0
#         if j % 2 == 0:                                # 1 0 1 0
#             print("1",end=" ")                        # 1 0 1 0
#         else:                                         # 1 0 1 0
#             print("0",end=" ")
#     print()

#Q.5)
# for i in range(1,5):                                    # 1 2 3 4
#     for j in range(4):                                  # 2 3 4 5
#         print(i+j,end=" ")                              # 3 4 5 6
#     print()                                             # 4 5 6 7

#Q.6)
# for i in range(1,5):                                    # 0 1 0 1
#     for j in range(4):                                  # 1 0 1 0
#         if (i+j) % 2 ==0:                               # 0 1 0 1
#             print("1",end=" ")                          # 1 0 1 0
#         else:
#             print("0",end=" ")
#     print()


#Q.7)
# for i in range(0,4):                                      # 1 0 0 0 
#     for j in range(4):                                    # 0 1 0 0
#         if i == j:                                        # 0 0 1 0
#             print("1",end=" ")                            # 0 0 0 1
#         else:
#             print("0",end=" ")
#     print()


#Q.8)
# for i in range(0,5):                                       # * * * * *
#     for j in range(5):                                     #   * * * *
#         if i <= j:                                         #     * * *
#             print("*",end=" ")                             #       * *
#         else:                                              #         *
#             print(" ",end =" ")
#     print()

#Q.9)
# for i in range(0,5):                                        # * * * * * *
#     for j in range(5):                                      # *         *
#         if i == 0 or i==5-1 or j==0 or j== 5-1:             # *         *
#             print("*",end=" ")                              # * * * * * *
#         else:
#             print(" ",end=" ")
#     print()


#================Trangale===============

#Q.1)
# for i in range(1,6):                                         # *
#     for j in range(i):                                       # * *
#         print("*",end=" ")                                   # * * *
#     print()                                                  # * * * *
                                                               # * * * * *

#Q.2)
# for i in range(5,0,-1):                                        # * * * * *
#     for j in range(i):                                         # * * * *
#         print("*",end=" ")                                     # * * *
#     print()                                                    # * *
                                                                 # *
#Q.3)
# num=1                                                            # 1
# for i in range(1,5):                                             # 2 3
#     for j in range(i):                                           # 4 5 6
#         print(num,end=" ")                                       # 7 8 9 10
#         num +=1
#     print()


# #Q.4)
# for i in range(1,5):                                               # 0 
#     for j in range(i):                                             # 0 1
#         print(j,end=" ")                                           # 0 1 2
#     print()                                                        # 0 1 2 3

#==============Pyramid============

#Q.1)
# for i in range(5):
#     for j in range(9):
#         if j >=4-i and j <=4+i:
#             print("*",end = " ")
#         else:
#             print(" ",end= " ")
#     print()


#Q.2)
# for i in range(1,6):
#     for j in range(5-i):
#         print(" ",end = " ")

#     for k in range(2*i-1):
#         print("*",end =" ")
#     print()

#Q.3)
# for i in range(5,0,-1):
#     for j in range(5-i):
#         print(" ",end=" ")

#     for m in range(2*i-1):
#         print("*",end=" ")
#     print()


#Q.4)
# for i in range(1,6):
#     for j in range(5-i):
#         print(" ",end=" ")
#     for a in range(2*i-1):
#         print(i,end=" ")
#     print()
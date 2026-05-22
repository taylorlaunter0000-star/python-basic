# import pandas as pd 
# df = pd.read_csv("data.csv")
# df.loc[7, 'Duration'] = 45
# df['Date'] = pd.to_datetime(df['Date'], format='mixed')
# df.fillna({"Calories": 130}, inplace=True)
# df.dropna(subset = 'Date', inplace= True)
# df.drop_duplicates(inplace= True)   
# df.to_csv('output.csv', index= False)


# from matplotlib import pyplot as plt
# x = [1,2,3,4,5]
# y=[2,3,5,7,11]
# x1 = [6,7,8,9,10]
# y1=[2,3,4,7,11]

# plt.plot(x,y,marker='o',linestyle = '--',color='b',label="Prime Numbers")
# plt.plot(x1,y1,marker='o',linestyle = '-' , color='r',label="Numbers")
# plt.xlabel("X Axis")
# plt.ylabel("Y Axis")
# plt.table('Prime Number plot ')
# plt.legend()
# plt.grid()
# plt.show()


#lambda
square = lambda x : x ** 2
for i in range(1,7):
    print(square(i))
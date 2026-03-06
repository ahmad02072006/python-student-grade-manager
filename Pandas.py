import pandas as pd
from pandas import Series

obj=Series([1,-3,4.6])
print(obj)

obj2=Series([3,6,-5,'ahmad',True])
print(obj2)

print(obj.values)
print(obj2.values)

print(obj.index)
print(obj2.index)

print(obj[1])

obj3=Series([10,20,30,40],index=['a','b','c','d'])
print(obj3)

print(obj3['a'])
print(obj3['d'])

print(obj3[['a','c','d']])

print(obj3[obj3/2>15])
print(obj*2)


#2
car_dict={'Malibu':40000,
          'Lacetti':20000,
          'Toyota':25000,
          'Kia':30000,
          'Honda':38000
          }

cars1=Series(car_dict)
print(cars1)
print(cars1['Kia'])
print(cars1.index)
print(cars1.values)
print(cars1[['Toyota','Honda',"Kia"]])

models=['Malibu','Lacetti','Toyota','Mazda','Kia','Honda','Bmw']
cars2=Series(car_dict,index=models)
print(cars2)

#3
print(cars2.isnull())
print(cars2.notnull())

print(cars1+cars2)

cars2.name='Avtosalon'
print(cars2)

print(cars2.hasnans)
print(cars2.dtype)

obji=Series([56,89,'Apple',"True",67.6],index=['a','b','c','d','e'])
print(obji)

print(obji.is_unique)
print(obji.shape)
print(obji.size)
print(obji.iloc[2])
print(obj2.iloc[0])

print(obji.loc['c'])

print(obj3.max())
print(obj3.idxmax())
print(obj3.mean())

print(obj3.min())
print(obj3[obj3.idxmin()])

obji.index.name='Index'
print(obji)

obj4=Series([747,9209,13,42,9281,673])
print(obj4)
print(obj4.sort_values())


#DATA FRAME
from pandas import DataFrame
data={
    'Yili':[2021,2020,2019,2018,2017,2016,2015,2010],
    'Aholisoni':[33.9,33.5,32.9,32.2,31.9,31.3,30,28.5,],
    'Temp':[1.54,1.48,1.56,1.62,1.66,1.164,1.87,1.52]
}

df=DataFrame(data)
print(df)

print(df.head())
print(df.shape)

print(df.columns)
df=DataFrame(data,columns=['Yili','Temp','Aholisoni'])
print(df)

df=DataFrame(data,columns=['Aholisoni','Temp','Yili'],index=['a','b','c','d','e','f','g','h'])
print(df)

print(df['Yili'])

val=pd.Series([1700,1650,1300],index=['a','d','h'])
print(val)

df['YAIM']=val
print(df)

val1=[1700,1670,1600,1590,1550,1300,1250,1210]
df['YAIM']=val1
print(df)


df['1500+']=df['YAIM']>1500
print(df)

del df['1500+']
print(df)

#2
data2={
    'Uzbekistan':{2021:33.9,2020:33.5,2019:32.9,2018:32.5,2017:31.9},
    'Kazakhstan':{2021:18.9,2020:18.7,2019:18.5,2018:18.3,2017:18.1}
}
df2=DataFrame(data2)
print(df2)

df2.index.name='Yil'
print(df2)

df3=DataFrame(data2,index=[2019,2018,2017])
print(df3)
print(df2.T)

print(df2.values)
print(df2)

print(df2.index)
print(df2.columns)

df_uz=df2.loc[[2019,2018,2017],['Uzbekistan']]
print(df_uz)


#3 INDEXES

print(df2.index)
print(df.columns)

usernames={
    'anvar':'anvarbek223',
    'olim':'olimtoy',
    'maryam':'mary334455',
    'javohir':'javohir'
}

emails={
    'anvar':'anvar@gmail.com',
    'olim':'olim@gmail.com',
    'maryam':'mary33@gmail.com',
    'javohir':'445@gmail.com'
}

data={
    'username':usernames,
    'email':emails
}

df4=DataFrame(data)
print(df4)

data2={
    'username':{'olim':'olimjon21','maryam':'maryam2020'},
    'email':{'olim':'olimjon21@gmail.com','maryam':'maryam20@gmail.com'}
}

df5=df4._append(DataFrame(data2))
print(df5)

newind=pd.Index(['olim','nafisa','hamida'])
print(df4)
print(newind)

print(newind.isin(df2.index))
print(df4.index.difference(newind))

print(df5.index.union(newind))
print(df5.index)
print(df5.index.delete(3))

print(newind.drop('hamida'))
print(df5.index.drop('olim'))

print(df5.index.insert(1,'ahmad'))

print(df5.index.is_unique)
print(df5.index.unique())

data={
    'Yili':[2021,2020,2019,2018,2017,2016,2015,2010],
    'Aholisoni':[33.9,33.5,32.9,32.2,31.9,31.3,30,28.5,],
    'Temp':[1.54,1.48,1.56,1.62,1.66,1.164,1.87,1.52]
}
df=DataFrame(data)
print(df)

df.index=[21,20,19,18,17,16,15,10]
print(df)

ind=[21,20,19,18,17,16,15,10]
ind.sort()
print(ind)

df=df.reindex(ind)
print(df)


df1=df.reindex([20,21])
print(df1)

df=df.reindex(range(10,22))
print(df)

df=df.reindex(range(10,22))
# df=df.ffill().bfill()
df=df.interpolate()
print(df)

m=df.reindex(columns=['Yili','Aholisoni'])
print(m)

print(df.sample())

print(df.loc[[15,18,20],['Aholisoni','Temp']])



#4
data={
    'Yili':[2021,2020,2019,2018,2017,2016,2015,2010],
    'Aholisoni':[33.9,33.5,32.9,32.2,31.9,31.3,30,28.5,],
    'Temp':[1.54,1.48,1.56,1.62,1.66,1.164,1.87,1.52]
}

df=DataFrame(data)
print(df)

df2=df.drop(2)
df2=df.drop([6,7])
print(df2)
print(df)

df3=df.drop('Yili',axis=1)
print(df3)

df3=df.drop(columns='Yili')
print(df3)
df.drop(columns=['Temp'],inplace=True)
print(df)


#5 Series
data={
    'Yili':[2021,2020,2019,2018,2017,2016,2015,2010],
    'Aholisoni':[33.9,33.5,32.9,32.2,31.9,31.3,30,28.5,],
    'Temp':[1.54,1.48,1.56,1.62,1.66,1.164,1.87,1.52]
}

df=DataFrame(data)
print(df)

print(df)
data1=df['Aholisoni']
print(data1)

data2=df[['Aholisoni']]
print(data2)

print(data1[0])

print(data1[0:3])

df.index=[21,20,19,18,17,16,15,10]
print(df)

datas=df['Aholisoni']
print(datas[[19,21,17]])


import numpy as np
obj=pd.Series(np.arange(8.),index=['a','b','c','d','e','f','g','h'])
print(obj)

print(obj[0:5])
print(obj[['a','c','f','g']])

obj['a':'f']=20
print(obj)
obj[2:4]=30
print(obj)

print(obj[obj>20])



#Dataframe elementlarini tanlash

uz={2020:33.5,2019:32.9,2018:32.5,2017:31.9,2016:31.4,2015:30.9}
kz={2020:18.8,2019:18.5,2018:18.3,2017:18.3,2016:17.8,2015:17.6}
tj={2020:9.3,2019:9.3,2018:9.1,2017:8.9,2016:8.7,2015:8.4}
kg={2020:6.5,2019:6.4,2018:6.3,2017:6.2,2016:6.1,2015:6.0}
tr={2020:6.0,2019:5.9,2018:5.9,2017:5.8,2016:5.6,2015:5.6}

df=DataFrame({'Uzbekistan':uz,
              'Kazakhstan':kz,
              'Tajikistan':tj,
              'Kyrgyzstan':kg,
              'Turkmenistan':tr
              })

print(df)

print(df['Uzbekistan'])
print(df[['Tajikistan']])


print(df['Turkmenistan'].to_numpy())
print(df[1:4])

print(df.loc[[2015,2016,2017]])
print(df.iloc[[0,2,3]])

print(df>15)
print(df[df>81])


print(df['Turkmenistan'][df['Turkmenistan']>5.8])

dftj=df["Tajikistan"]
print(dftj[dftj>9.0])

df2=df.transpose(copy=True)
print(df2)
print(df2[2015])

print(df2.loc[['Kyrgyzstan']])
print(df2[df2>5])

print(df2[2018][df2[2018]>9.0])







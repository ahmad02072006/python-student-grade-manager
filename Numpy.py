data1=[7,49,3,1]
import numpy as np
arr1=np.array(data1)
print(arr1)

print(arr1.ndim)

arr2=np.array([[1,2,3,4]])
print(arr2)
print(arr2.ndim)

arr2d=np.array([[10,11,12],[13,14,15]])
print(arr2d)

arr3=np.array([[[1,2,3,4]]])
print(arr3)
print(arr3.ndim)

arr3d=np.array([[[12,23,13,3],[3,13,41,13]],[[4,12,41,2],[3,94,56,21]]])
print(arr3d)

print(arr1.size)
print(arr2.shape)
print(arr3d.shape)


arrzero=np.zeros(shape=(3,4))
arrone=np.ones((2,3))
print(arrzero)
print(arrzero.ndim)
print(arrone)
print(arrone.ndim)

x=np.arange(3,10)
print(x)

arr4=np.random.rand(2,3)
print(arr4)

arr5=np.random.randint(15,size=(3,5))
print(arr5)
print(arr5.ndim)

arr6=np.random.randn(2,3)
print(arr6)

a=np.array([[4,5,6,7],[5,2,9,12]])
y=np.ones_like(a)
print(y)
b=np.zeros_like(a)
print(b)



arr1=np.array([1,6,8],dtype=np.float64)
print(arr1)
print(arr1.dtype)

arr=np.array([1,2,4,6])
print(arr.dtype)

float_arr=arr.astype(np.float64)
print(float_arr)
print(float_arr.dtype)

int_arr=arr1.astype(np.int32)
print(int_arr.dtype)

arr2=np.array([8.9,3.2,15.9,45.32])
data=arr2.astype(np.int64)
print(data)
print(data.dtype)

arr=np.array([10,20,30,40,50,60])
print(arr[0])
print(arr[5])
print(arr[1:4])
sliced_arr=arr[2:5].copy()
sliced_arr[:]=1
print(arr)
print(sliced_arr)


arr2d=np.array([[1,2,3,4],[5,6,7,8],[10,11,12,13]])
print(arr2d)

print(arr2d[2,1])
print(arr2d[1,3])

print(arr2d[0,1:])
print(arr2d[0:2,0:2])

arr3d=np.array([[[10,20,30],[40,50,60]],[[100,200,300],[400,500,600]],
                [[1000,2000,3000],[4000,5000,6000]]])
print(arr3d)
print(arr3d.ndim)

print(arr3d[1,1,1])
print(arr3d[2,0,2])

print(arr3d[0:2,0:,1:])
print(arr3d[0:3,0:,2:])


b=np.arange(0,9)
print(b)
print(b.reshape(3,3 ))


arr2d=np.array([[10,11,12],[13,14,15]])
print(arr2d)
print(arr2d.size)
print(arr2d.reshape(3,2))

names=np.array(['Hasan','Husan','Ahmad','Mirzabek','Hasan','Javohir'])
print(names)

data=np.random.randn(6,3)
print(data)

print(names=='Hasan')
print(data[names=="Hasan"])
print(data[names=='Ahmad'])
print(data[names!='Hasan'])
print(data[names=='Hasan',1:])

mask=(names=='Mirzabek')|(names=='Javohir')
print(mask)
print(data[mask])

data[data<0]=0
print(data)

a=np.arange(0,15).reshape(3,5)
print(a)
print(a.ndim)
print(a.size)
print(a.shape)
print(a.dtype)

arr12=np.arange(0,10)
print(arr12)
print(np.resize(arr12,(2,5)))
print(np.resize(arr12,(2,6)))
print(np.resize(arr12,(3,2)))

b=np.array([[1,2,3,4],[4,5,6,7]])
print(b)
print(b.T)

print(b.swapaxes(1,0 ))

a=np.array([34,891,81,64,25])
print(np.sqrt(a))
b=np.arange(1,6)
print(np.square(b))
c=np.random.randn(6)
q,b=np.modf(c)
print(q)
print(b)

d=np.random.randn(7)
print(np.sign(d))

print(np.isnan(d))

a1=np.array([[1,3,4,3],[3,91,13,5]])
print(a1)

a2=np.array([[2,4],[72,1],[323,5],[42,90]])
print(a2)
a3=a2.T
print(np.add(a3,a1))

arr2=np.random.randn(4)
arr3=np.random.randn(4)
print(np.multiply(arr2,arr3))

print(np.maximum(a3,a1))
print(np.mod(a3,a1))

print(arr2)
print(arr3)

print(np.greater(arr2,arr3))
print(np.less(arr2,arr3))

xarr=np.array([10,20,30,40,50])
yarr=np.array([100,200,300,400,500])

cond=np.array([True,False,True,True,False])
print(np.where(cond,xarr,yarr))

arr=np.random.randn(4,4)
print(arr)

print(np.where(arr<0,-2,2))

print(np.divide(yarr,xarr))

print(np.sum(yarr))
print(np.sum(arr))
print(a2)
print(a2.sum(axis=1))
print(a2.sum(axis=0))

print(a1)
print(np.mean(a1))


arr1=np.array([[34,81,13,231],[323,42,3,30],[90,83,12,54]])
print(arr1)

print(arr1.mean(axis=1))
print(np.mean(arr1,axis=0))

data=[7,9,12,11]
print(np.cumsum(data))

print(arr1)
print(np.max(arr1))
print(np.min(arr1))
print(arr1.max(axis=1))
print(np.min(arr1,axis=0))

arrx=np.random.rand(5)
print(arrx)
print(np.sort(arrx))

print(np.sort(arr1))
print(np.sort(arr1,axis=0))

print(-np.sort(-arrx))

names=np.array(['Sarvar','Ahmad','Mahmud','Hasan','Sarvar','Temur','Ahmad'])
print(np.unique(names))

arr1=np.array([2,7,12,89,45,76])
arr2=np.array([34,89,11,12])
print(np.isin(arr2,arr1))
print(np.isin(arr1,arr2))

print(np.setdiff1d(arr1,arr2))
print(np.setdiff1d(arr2,arr1))
np.save('numpy_practise.py',names)

arr1=np.array([[34,81,13,231],[323,42,3,30],[90,83,12,54]])
print(arr1)
print(np.argmax(arr1,axis=0))


#1
import numpy as np
arr=np.array([1,2,3,4,5])
print(arr.shape)
print(arr.dtype)
print(arr.ndim)

#2
arrzero=np.zeros(10)
arrones=np.ones(10)
print(arrzero)
print(arrones)
arrr=np.arange(5,51)
print(arrr)

print(arrones.reshape(2,5))

print(np.resize(arrr,(5,9)))


#3
arr1=np.array([10,20,30,40,50])
print(arr1[0])
print(arr1[-1])
print(arr1[1:4])

#4
a=np.array([1,2,3])
b=np.array([4,5,6])
print(np.add(a,b))
print(np.multiply(a,b))
print(np.square(a))

#5
arr2d=np.arange(1,10).reshape(3,3)
print(arr2d)
print(arr2d.ndim)

print(arr2d[0:,:1])
print(arr2d[0,0:])
print(arr2d[:,1:2])
print(arr2d[2,2])

#6
arr3=np.array([[1,2,3,4,5,6],[7,8,9,10,11,12]])
print(arr3)
print(arr3.reshape(3,4))
print(arr3.reshape(4,3))

#7
arr4=np.array([5,10,15,20,25])
print(arr4[arr4>10])
print(arr4[arr4%5==0])

#8
scores=np.array([78,85,90,88,76,95])
print(np.mean(scores))
print(np.median(scores))
print(np.std(scores))
print(np.max(scores))
print(np.min(scores))


#9
data=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(data)

print(np.sum(data,axis=1))
print(data.sum(axis=0))

#10
num=np.array([1,2,3])
results=num+10
print(results)

#11
rnumber=np.random.randint(1,100,size=(5,5))
print(rnumber)

print(np.max(rnumber))
print(np.argmax(rnumber))

#12
arr5=np.array([10,20,30,40,50])
normalized=(arr5-arr5.min())/(arr5.max()-arr5.min())
print(normalized)



#13
arr6=np.array([1,2,3,4,5,6])
cond=arr6%2!=0
print(np.where(cond,1,arr6))


import numpy as np
 
a = np.array([1, 5])
print("First input array is: ", a)
 
v = np.array([3, 4, 2])
print("Second input array is: ", v)
 
print("\nResultant convolution between a and v using 'full' mode is:")
print(np.convolve(a, v, mode='full'))


import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

arr=np.array([20,22,21,23,24,25,26,27,28])
k=7

weights=np.ones(k)/k
moving_avg_convolve=np.convolve(arr,weights,mode='valid')
print(moving_avg_convolve)






#1
arr=np.arange(1,21).reshape(4,5)
print(arr)
print(arr.shape)
print(arr.ndim)


#2
arr2=np.arange(1,17).reshape(2,2,4)
print(arr2)

print(arr2[1])
print(arr2[0:,0:,0])

print(arr2[0:,1:2,1:3])

#3
arr3=np.random.randint(0,101,size=15)
print(arr3)
print(arr3[arr3>50])
print(arr3[arr3%2==0])

cond=arr3%2==0
print(np.where(cond,True,False))

print(len(arr3[arr3%2==0]))

#4
arr4=np.array([4,78,12,89,11,90])
print(arr4.mean())
print(np.min(arr4))
print(np.max(arr4))

normalized=(arr4-arr4.min())/(arr4.max()-arr4.min())
print(normalized)

#5
a=np.array([-3,220,47,-12,192,78,569,-1])
cond=a<0
print(np.where(cond,0,a))

con2=a>100
print(np.where(con2,100,a))

a[a<0]=0
a[a>100]=100
print(a)


#7
b=np.array([[100,93],
            [101,78],
            [102,90],
            [103,96],
            [104,100]])

print(b)
scores=b[:,1]
print(scores)


print(np.argsort(scores))
sorted_data=b[np.argsort(-b[:,1])]
print(sorted_data)

top_3=sorted_data[:3]
print(top_3)
nums=[[1,2,3],
      [4,5,6],
      [7,8,9]]
nums1=[[10,11,12],
       [13,14,15],
       [16,17,18]]
sum=[[0,0,0],
     [0,0,0],
     [0,0,0]]
proudects=[[0,0,0],
           [0,0,0],
           [0,0,0]]
for i in range(3):
    for j in range(3):
        sum[i][j]=nums[i][j]+nums1[i][j]
        proudects[i][j]=nums[i][j]*nums1[i][j]
print(sum)
print(proudects)
import pandas as pd
import numpy as np
arr=np.array([10,15,18,22])
s = pd.Series(arr)
print(s)

import pandas as pd
import numpy as np
arr=np.array(['a','b','c','d'])
s=pd.Series(arr)
index=['first','second','third','fourth'])
print(s)

import pandas as pd
s = pd.Series(50, index=[0, 1, 2, 3, 4])
print(s)

import pandas as pd
d = {'Name': 'Hardik', 'Iplteam': 'MI', 'Runs': 1500}
s = pd.Series(d)
print(s)

import pandas as pd
s1 = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])
s2 = pd.Series([10, 20, 30, 40, 50], index=['a', 'b', 'c', 'd', 'e'])
s3 = pd.Series([5, 14, 23, 32], index=['a', 'b', 'c', 'd'])
print('To Add Series1 & Series2')
print('---------------------------------------------')
print(s1 + s2)
print('To Add Series2 & Series3')
print('---------------------------------------------')
print(s2 + s3)
print('To Add Series2 & Series3 and Filled Non Matching Index with 0')
print('---------------------------------------------')
print(s2.add(s3, fill_value=0))

import pandas as pd
s = pd.Series([1, 2, 3, 4, 5])
print('To Multiply all values in a Series by 2')
print('---------------------------------------------')
print(s * 2)
print('To Find the Square of all the values in a Series')
print('---------------------------------------------')
print(s ** 2)
print('To print all the values in a Series that are greater than 2')
print('---------------------------------------------')
print(s[s > 2])

import pandas as pd
import numpy as np
arr = np.array([10, 15, 18, 22, 55, 77])
s = pd.Series(arr)
print(s)
print(s.loc[:2])
print(s.loc[3:4])
print(s.loc[2:3])

import pandas as pd
import numpy as np

arr = np.array([10, 15, 18, 22, 55, 77])
s = pd.Series(arr)

print(s)
print(s.iloc[:2])
print(s.iloc[3:4])
s.iloc[2:3]

import pandas as pd
import numpy as np

arr = np.array([10, 15, 18, 22, 55, 77])
s = pd.Series(arr)

print(s)
print(s[1])
print('\n')
print(s[3:4])
s[:3]

import pandas as pd
name = pd.Series(['Hardik', 'Virat'])
team = pd.Series(['MI', 'RCB'])
dic = {'Name': name, 'Team': team}
df = pd.DataFrame(dic)
print(df)

import pandas as pd
l=[
    {'Name': 'Sachin', 'SirName': 'Bhardwaj'},
    {'Name': 'Vinod', 'SirName': 'Verma'},
    {'Name': 'Rajesh', 'SirName': 'Mishra'}
]
df1 = pd.DataFrame(l)
print(df1)

import pandas as pd
l=[
    {'Name': 'Sachin', 'SirName': 'Bhardwaj'},
    {'Name': 'Vinod', 'SirName': 'Verma'}
]
df1 = pd.DataFrame(l)
print(df1)
for(row_index, row_value) in df1.iterrows():
    print('\n Row index is ::', row_index)
    print('Row Value is::')
    print(row_value)

import pandas as pd
l=[
    {'Name': 'Sachin', 'SirName': 'Bhardwaj'},
    {'Name': 'Vinod', 'SirName': 'Verma'}
]
df1 = pd.DataFrame(l)
print(df1)
for(col_name, col_value) in df1.iteritems():
    print('\n')
    print('Column Name is ::', col_name)
    print('Column Values are::')
    print(col_value)

import pandas as pd
empdata = {
    'empid': [101, 102, 103, 104, 105, 106],
    'ename': ['Sachin', 'Vinod', 'Lakhbir', 'Anil', 'Devinder', 'UmaSelvi'],
    'Doj': ['12-01-2012', '15-01-2012', '05-09-2007', '17-01-2012', '05-09-2007', '16-01-2012']
}
df = pd.DataFrame(empdata)
print(df)
#question-1
name = "piyush"
age = 18
Goal = "data engineer"
print(name)
print(age)
print(Goal)

#question-2
pi = 3.14159
diameter = 10
radius = diameter / 2
area = pi * radius * radius
print(area)

#question-3
total_candies = 247
each_get = total_candies // 4
left_candies = each_get - total_candies
print(f"Each friend gets: {each_get} candies")
print(f"left candies: {left_candies}")

#question-4
a = 10
b = 25
a = b
b = a

print(a,b)

#question-5
score = 50

new_score = ((50 + 20) * 2 - 15) / 5
print(new_score)

#question-6
print(2+3*4)
print((2+3)*4)
print(10 -6//2)
print(5-3 // 2) #all-correct before run!

#question-7
#1.int , 2.float , 3.string , 4. divide , 5.int , 6. int

#question-8
data_pipe = 1250
batch = 200
num_batch = data_pipe // 200
rows_remain = data_pipe - num_batch
print(num_batch)
print(rows_remain)

candies = 173
candy_per_frnd = 173 // 5
left_candy = candies - candy_per_frnd
print(candy_per_frnd)
print(left_candy)

x = 7
y = 3

x = y
y = x
print(x,y)


row = 980
batch = 150

total_batch = 980 // 150
remain_row = row - (total_batch * 150)
percentage = (remain_row / row) %100

#type of 8/4 is float and 8 // 4 is int
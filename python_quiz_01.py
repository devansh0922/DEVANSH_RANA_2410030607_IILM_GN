#01-01
print(1+2+3+4+5)

#02-01
n = 1
s = 0
while n <= 100:
    s = s + n
    n = n + 2
print(s)

#02-02
num = int(input("Enter a positive num: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

#03-01
print('*' * 5)
print('# ' * 5)

#04-01
name = "Devansh"
address = "Greater Noida, Uttar Pradesh, India"

print(name)
print(address)

#05-01
x = 1
y = 0
print(x and y) #0
print(x or y) #1
print(not x) #False
print(not y) #True

#06-01
num1 = int(input("Enter first integer: "))
num2 = int(input("Enter second integer: "))

if num1 < num2:
    print(num1, num2)
else:
    print(num2, num1)

#07-01
adult = int(input("Are you an adult? (1 if you are an adult, 0 if you are minor): "))
married = int(input("Are you married? (1 if you are married, 0 if you are single): "))

if adult == 1 and married == 1:
    print("You are an adult who is married.")
elif adult == 1 and married == 0:
    print("You are an adult who is single.")
elif adult == 0 and married == 1:
    print("You are a minor who is married.")
else:
    print("You are a minor who is single.")

#08-01
for num in range(2, 13):
    is_prime = True
    
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    
    if is_prime:
        print(num, ": Prime number")
    else:
        print(num, ": Composite number")

#09-01
for num in range(100, 1000):
    hundreds = num // 100
    tens = (num // 10) % 10
    ones = num % 10
    
    if num == hundreds**3 + tens**3 + ones**3:
        print(num)

#10-01
l1 = ['I like', 'I love']
l2 = [' pancake.', ' kiwi juice.', ' espresso.']

for i in l1:
    for j in l2:
        print(i + j)

#11-01
person = {'Name': 'David Doe', 'Age': 26, 'Weight': 82, 'Job': 'Data scientist'}

person['Father'] = 'John Doe'

print(person)

#12-01
lst = [5, 6, 3, 9, 2, 12, 3, 8, 7]

# Find index of largest value
max_index = 0
for i in range(len(lst)):
    if lst[i] > lst[max_index]:
        max_index = i

# Swap largest value with last element (without temp variable)
lst[max_index], lst[-1] = lst[-1], lst[max_index]

print(lst)

#13-01
arr = [[1, 2], [3, 4], [5, 6]]

new_arr = []

for sub in arr:
    for num in sub:
        new_arr.append(num)

print(new_arr)

#14-01
maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}

average = sum(maria.values()) / len(maria)

print(average)

#15-01
import copy

school = {
    'kim': {'age': 16, 'hei': 170, 'grade': 3},
    'lee': {'age': 15, 'hei': 168, 'grade': 2},
    'choi': {'age': 14, 'hei': 173, 'grade': 1}
}

school2 = copy.deepcopy(school)

print(school is school2)

#16-01
scores = (('Hyun', 88, 95, 90),
          ('Kang', 85, 90, 95),
          ('Park', 70, 90, 80),
          ('Hong', 90, 90, 95))

# Unpack using zip
names, english, math, science = zip(*scores)

# Calculate average of math scores
average = sum(math) / len(math)

print(average)

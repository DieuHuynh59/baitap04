import random

list=[]
for i in range(10):
    list.append(random.randint(1,20))

def print_list():
    for item in list:
        print(item, end=', ')
# 1. Write a Python program to sum all the items in a list

def ex_01():
    sum=0
    for item in list:
        sum += item
    print(f"\nTổng các số trong list là: {sum}")

# 2. Write a Python program to multiply all the items in a list.
def ex_02():
    product=1
    for item in list:
        product *= item
    print(f"\nTích các số trong list là: {product}")

# 3. Write a Python program to get the largest number from a list.
def ex_03():
    biggest=list[0]
    for item in list:
        if item > biggest:
            biggest = item
    print("số lớn nhất là:", biggest)

# 4. Write a Python program to get the smallest number from a list
def ex_04():
    smallest=list[0]
    for item in list:
        if item < smallest:
            smallest =item
    print("số nhỏ nhất là:", smallest)

# 5. Write a Python program to count the number of strings from a given list of
# strings. The string length is 2 or more and the first and last characters are the
# same.
def ex_05():
    chuoi=input("nhập một chuỗi:").split()
    count=0
    for item in chuoi:
        if len(item)>=2 and item[0]==item[-1]:
            count+=1
    print("số chuỗi phù hợp trong list là:", count)

# 6. Write a Python program to get a list, sorted in increasing order by the last
# element in each tuple from a given list of non-empty tuples.
def ex_06():
    chuoi2= [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
    chuoi2.sort(key=lambda x:x[-1])
    print("danh sách cuối cùng:",chuoi2)



if __name__ == '__main__':
    print_list()
    ex_01()
    ex_02()
    ex_03()
    ex_04()
    ex_05()
    ex_06()


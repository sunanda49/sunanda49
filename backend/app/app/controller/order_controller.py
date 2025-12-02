import re
import numpy as np
import matplotlib.pyplot as plt


def isPalindrome(data):
    reversed_string = data[::-1]
    return data == reversed_string


def get_order():
    a = 'Hello World'
    print(a[1], a[2], a[3], a[4])  # e l l o
    
    for item in a:
        print(item)
    
    if "ello" in a:
        print('Yes, "ello" is present')
    if "xyz" not in a:
        print('"xyz" not in a')
    
    print(len(a))
    print('yes it is' in a)
    
    # slicing examples
    a = " Hello, World"
    print(a[2:8])
    print(a[:5])
    print(a[2:])
    print(a[-5:-1])
    print(a.upper())
    print(a.strip())
    print(a.replace("Hello", "Hi"))
    print(a.split(','))
    
    # regex
    x = re.search('^Hello', a.strip())  # strip leading space
    if x:
        print('Matched with Hello')
    else:
        print('Not matched')
    
    # palindrome test
    word = 'ala'
    if isPalindrome(word):
        print(f"{word} is a palindrome")
    else:
        print(f"{word} is not a palindrome")
    
    # simple class
    class MyClass:
        x = 5
    
    obj = MyClass()
    print("Value from class:", obj.x)
    
    # plotting Toyota data
    x = np.array([1, 4, 6, 8, 10, 15, 20])
    y = np.array([200, 180, 190, 150, 170, 130, 100])
    plt.scatter(x, y, color='green')
    
    # plotting Hyundai data
    x2 = np.array([2, 4, 5, 9, 10, 13, 18])
    y2 = np.array([190, 175, 132, 176, 112, 80, 95])
    plt.scatter(x2, y2, color='orange')
    
    plt.title('CARS AGE-TOP SPEED DIAGRAM')
    plt.xlabel('Age')
    plt.ylabel('Top Speed')
    plt.legend(labels=['Toyota', 'Hyundai'], loc='upper right')
    plt.show()

    xx=np.array(['A','B','C'])
    yy=np.array([13,9,25])
    plt.bar(xx,yy, color='green')
    plt.xlabel('Age')
    plt.ylabel('Top Speed')
    plt.show()

    try:
            print(x_not_defined)  # This variable is not defined
    except NameError:
            print("Variable is not defined")
    except:
            print("Something else went wrong")

    return {"message": "fetching order data"}

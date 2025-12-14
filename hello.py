import numpy as np

def create_array():
    print("\nArray Creation")
    print("1. 1D Array")
    print("2. 2D Array")
    print("3. 3D Array")
    ch = int(input("Enter your choice: "))

    if ch == 1:
        n = int(input("Enter number of elements: "))
        data = list(map(int, input("Enter elements(seperated by space): ").split()))
        arr = np.array(data)

    elif ch == 2:
        r = int(input("Enter rows: "))
        c = int(input("Enter columns: "))
        i=r*c
        data = list(map(int, input(f"Enter {i} elements(seperated by space): ").split()))
        arr = np.array(data).reshape(r, c)

    elif ch == 3:
        d = int(input("Enter depth: "))
        r = int(input("Enter rows: "))
        c = int(input("Enter columns: "))
        i=d*r*c
        data = list(map(int, input(f"Enter {i} elements(seperated by space): ").split()))
        arr = np.array(data).reshape(d, r, c)

    else:
        print("Invalid choice")
        return None

    print("\nArray Created:")
    print(arr)

    while True:
        print("\n1. Indexing")
        print("2. Slicing")
        print("3. exit")
        op = int(input("Enter choice: "))

        if op == 1:
            index = tuple(map(int, input("Enter index: ").split()))
            print("Result:", arr[index])

        elif op == 2:
            if arr.ndim == 1:
                s, e = map(int, input("Enter start end{seperated by space}: ").split())
                print(arr[s:e])

            elif arr.ndim == 2:
                rs, re = map(int, input("Row start end{seperated by space}: ").split())
                cs, ce = map(int, input("Col start end{seperated by space}: ").split())
                print(arr[rs:re, cs:ce])

            elif arr.ndim == 3:
                ds, de = map(int, input("Depth start end{seperated by space}: ").split())
                rs, re = map(int, input("Row start end{seperated by space}: ").split())
                cs, ce = map(int, input("Col start end{seperated by space}: ").split())
                print(arr[ds:de, rs:re, cs:ce])
        elif op==3:
            break
        else:
            print("choice is invalid!")

    return arr

def math_ops(arr):
    print("\nMathematical Operations")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    ch = int(input("Enter choice: "))

    data = list(map(int, input("Enter same size elements(seperated by space): ").split()))
    arr2 = np.array(data).reshape(arr.shape)

    if ch == 1:
        print(arr + arr2)
    elif ch == 2:
        print(arr - arr2)
    elif ch == 3:
        print(arr * arr2)
    elif ch == 4:
        print(arr / arr2)

def combine_split(arr):
    print("\n1. Combine Arrays")
    print("2. Split Array")
    ch = int(input("Enter choice: "))

    if ch == 1:
        data = list(map(int, input("Enter elements: ").split()))
        arr2 = np.array(data).reshape(arr.shape)
        print(np.vstack((arr, arr2)))

    elif ch == 2:
        n = int(input("Enter number of splits: "))
        print(np.array_split(arr, n))

def search_sort_filter(arr):
    print("\n1. Search")
    print("2. Sort")
    print("3. Filter")
    ch = int(input("Enter choice: "))

    if ch == 1:
        val = int(input("Enter value: "))
        print(np.where(arr == val))

    elif ch == 2:
        print(np.sort(arr))

    elif ch == 3:
        val = int(input("Enter minimum value: "))
        print(arr[arr > val])
def aggregates(arr):
    print("\n1. Sum")
    print("2. Mean")
    print("3. Median")
    print("4. Std Deviation")
    print("5. Variance")
    ch = int(input("Enter choice: "))

    if ch == 1:
        print("Sum:", np.sum(arr))
    elif ch == 2:
        print("Mean:", np.mean(arr))
    elif ch == 3:
        print("Median:", np.median(arr))
    elif ch == 4:
        print("Std Dev:", np.std(arr))
    elif ch == 5:
        print("Variance:", np.var(arr))

print("\nWelcome to NumPy Analyzer")
print("=========================================")
array = None

while True:
    print("\nChoose an option:")
    print("1. Create Array")
    print("2. Mathematical Operations")
    print("3. Combine or Split")
    print("4. Search Sort Filter")
    print("5. Aggregates")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        array = create_array()

    elif choice == 2:
        math_ops(array)

    elif choice == 3:
        combine_split(array)

    elif choice == 4:
        search_sort_filter(array)

    elif choice == 5:
        aggregates(array)

    elif choice == 6:
        print("Thank you for using the NumPy Analyzer!")
        break
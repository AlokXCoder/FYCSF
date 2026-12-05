reply = [True, True, True]


def request(pid):
    print(f"P{pid} requests critical section")
    for i in range(len(reply)):
        if i != pid:
            print(f"P{i} replies OK")
    return True


def main():
    p = int(input("Enter process id (0, 1 or 2): "))

    if request(p):
        print(f"P{p} enters critical section")
        print(f"P{p} exits critical section")


if __name__ == "__main__":
    main()
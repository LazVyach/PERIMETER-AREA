t = 'triangle'
r = 'rectangle'
c = 'circle'
rb = 'rhomb'
pi = 3.1415

GREEN = '\033[32m'
RED = '\033[31m'
RESET = '\033[0m'

print(f"{GREEN}WELCOME TO PERIMETER & AREA!{RESET}")

while True:


    
    start = str(input('Choose a figure (triangle, rectangle, circle or rhomb) or type "exit" '))
    if start == 'exit':
        break


    
    if start not in (t, r, c, rb):
        print(f'{RED}Incorrect input!{RESET}')
        continue


    
    if start == t:
        try:
            at = int(input("Enter the first side of triangle: "))
            bt = int(input("Enter the second side of triangle: "))
            ct = int(input("Enter the third side of triangle: "))
        except ValueError:
            print(f'{RED}Incorrect input!{RESET}')
            continue
        if min(at, bt, ct) <= 0:
            print(f"{RED}Sides must be positive!{RESET}")
            continue
        p = (at + bt + ct) / 2
        if at + bt > ct and bt + ct > at and ct + at > bt:
            print("Perimeter: ",at + bt + ct)
            print('Area: ',(p * (p - at) * (p - bt) * (p - ct)) ** 0.5)
        else:
            print(f"{RED}Error: A triangle with these sides cannot exist!{RESET}")


            
    if start == r:
        try:
            ar = int(input("Enter the first side of rectangle: "))
            br = int(input("Enter the second side of rectangle: "))
        except ValueError:
            print(f'{RED}Incorrect input!{RESET}')
            continue
        if min(ar, br) <= 0:
            print(f"{RED}Sides must be positive!{RESET}")
            continue
        print("Perimeter: ",2 * (ar + br))
        print("Area: ",ar * br)


        
    if start == c:
        try:
            rc = int(input("Enter the radius of the circle: "))
        except ValueError:
            print(f'{RED}Incorrect input!{RESET}')
            continue
        if rc <= 0:
            print(f"{RED}Radius must be positive!{RESET}")
            continue
        print("Perimeter: ",2 * pi * rc)
        print("Area: ",pi * (rc ** 2))


        
    if start == rb:
        try:
            da = int(input("Enter the first diagonal of the rhombus: "))
            db = int(input("Enter the second diagonal of the rhombus: "))
            arb = int(input("Enter the side of the rhomb: "))
        except ValueError:
            print(f'{RED}Incorrect input!{RESET}')
            continue
        if min(da, db, arb) <= 0:
            print(f"{RED}Sides and diagonales must be positive!{RESET}")
            continue
        print("Perimeter: ",arb * 4)
        print("Area: ",0.5 * da * db)
                       
        
    
        
        
        
    
    

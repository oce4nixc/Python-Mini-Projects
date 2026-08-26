command = ""
while True:
    command = input("> ")
    if command == "start":
       print("car started...")
    elif command == "stop":
         print("car stopped...")
    elif command == "help":
        print("""
start - to get car started
stop - to get car stopped
quit - to quit
""")
    elif command == "quit":
       break
    else:
        print("sorry, i dont understand")

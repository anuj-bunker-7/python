color=input ("enter a color:")
match color:
    case "Green":
        print("GO")
    case "Yellow":
        print("WAIT")
    case "Red":
        print("Stop")
    case _:
        print("Wrong Color")
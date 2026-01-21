attendace_today=[]
def mark_attendace(name):
    if name in attendace_today:
        return("already marked")
    else:
        attendace_today.append(name)
        return("attendace marked succesful")
    
print(mark_attendace("sawai"))
print(mark_attendace("sawai"))

from datetime import datetime




attendance={
    
}
def attendace_time(name):
    
        if name in attendance:
            return ("already marked")
        else:
            now=datetime.now()
            attendance[name]=now.strftime("%H:%M:%S")
            return ("marked succesful")
  


print(attendace_time("sawai"))
print(attendace_time("sumit"))
print(attendace_time("sawai"))
print(attendance)


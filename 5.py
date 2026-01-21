students = {
     101: "Rahul",
     102: "Amit", 
     103: "Neha" 
     }

def find_name(student_id):
    if student_id in students:
        return students.get(student_id)
        
    else:
        return("student not found")

print(find_name(101))
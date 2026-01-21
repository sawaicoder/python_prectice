student={
  101:"sawai",
  102:"prveen",
  103:"kunal"
}
def get_name(id):
    return student.get(id,"student not found")

print(get_name(103))
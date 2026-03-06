students={}
def add_student(name):
    students[name]=[]
def add_grade(name,grade):
    students[name].append(grade)

def average(name):
    grades=students[name]
    return sum(grades)/len(grades)




def save_data(filename):
    with open(filename,'w') as file:
        for name,grades in students.items():
            grades_str=','.join(str(grade)for grade in grades)
            file.write(f'{name}:{grades_str}\n')



def load_data(filename):
    try:
        with open(filename,'r') as file:
            for line in file:
                name,grades=line.strip().split(':')
                grades_list=list(map(float,grades.split(',')))
                students[name]=grades_list

    except FileNotFoundError:
        print('File not Found')

load_data('students.txt')
print(students)
name1=input("Name:")
add_student(name1)

while True:
    grade1=float(input(f"Grade for {name1}:"))
    if grade1==0:
        break
    
    add_grade(name1,grade1)

print(average(name1))

save_data('students.txt')














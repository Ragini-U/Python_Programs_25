n = int(input())
student_marks = {}
for i in range(n):
    name, *line = input().split()
    scores = list(map(float, line))
    student_marks[name] = scores
query_name = input()
sum=0
count=0
for i in student_marks.keys():
    if query_name==student_marks[name]:
         for i in range(len(student_marks[scores])):
            sum+=student_marks[scores]
            count+=1
print(sum/count)
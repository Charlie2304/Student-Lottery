# [Student Lottery]
# [Charlie Smith]
# [02/12/25]
# AS Computer Science

# Imports

import random

# Global Variables

students = ["Alfie", "Betty", "Charlie", "Deborah", "Eric", "Fin", "Grace", "Harry", "Ivy", "Jack", "Kyle", "Lola", "Michael", "Nelly", "Owen", "Polly", "Quandavious"]
num = 0
winner = ""

# Main Program

for i in range(0, 3):
    num = random.randint(0, len(students)-1)
    winner = students[num]
    print(winner, "is a winner")
    students.remove(winner)
    
    
    
    

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        shifts = 0

        while shifts != len(students):
            if (students[0] == sandwiches[0]):
                sandwiches.pop(0)
                students.pop(0)
                shifts = 0
            else:
                students.append(students.pop(0))
                shifts += 1

        return len(students)
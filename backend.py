from math import floor
import csv
import ast
import os

i = 0  # index of question

def loadData():
    filename = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kbc_database.csv")
    fieldnames = ['q', 'opt', 'a']
    data = []
    
    with open(filename, 'r', newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            fixed_row = {}
            for key, value in row.items():
                try:
                    fixed_row[key] = ast.literal_eval(value)
                except (ValueError, SyntaxError):
                    fixed_row[key] = value
            data.append(fixed_row)
    
    return data


def display_q(i):
    '''Displays a question and it's options then takes the answer.'''
    print(f"Question: {data[i]['q']}")
    print("Options:")
    print(f"\t(a) {data[i]['opt'][0]}, (b) {data[i]['opt'][1]}, (c) {data[i]['opt'][2]}, (d) {data[i]['opt'][3]}")

    while True:
        ans = input("Answer:\t").strip().lower()
        if ans in "abcd":
            break
    if data[i]['a'] == ans:
         return True, i+1
    else:
         return False, i+1
            
         
class Player:
    def __init__(self, name, age):
        self.score = 0
        self.name = name
        self.age = age
        
    def update(self, ans):
        if ans:
            self.score += 1
            
def sort(arr):
    '''Sorts the list according to players score'''
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j].score < arr[j + 1].score:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                
def leader_board(arr):
    '''Display the scores of playes'''
    print(f"  rank  score    name")
    for i in range(len(arr)):
        print(f"    {i+1}     {arr[i].score}     {arr[i].name}")
        
def eliminate(arr):
    '''eleminates the players with lower score'''
    sort(arr)
    n = len(arr)
    for i in range(int(n/2)):
        if arr[n-i-1].score == arr[int(n/2)].score:
            break
        else:
            arr.pop()


data = loadData()
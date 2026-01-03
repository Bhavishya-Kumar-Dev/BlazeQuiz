import csv
from random import randint
def questions():
    with open("BlazeQuiz/validation.csv","r",encoding="utf-8") as file:
        reader=csv.reader(file)
        lst=list(reader)
        dataset_len=len(lst)
        range_num=randint(1,dataset_len-20)
        question_set=[]
        for i in range(range_num,range_num+11):
            question_set.append(lst[i])
    question_lst=[]
    for i in range(1,11):
        temp_dic={
        "question":question_set[i][1],
        "reference":question_set[i][9],
        "options": [
            question_set[i][2],
            question_set[i][3],
            question_set[i][4],
            question_set[i][5],
        ],
        "correct": int(question_set[i][6])
        }
        question_lst.append(temp_dic)
    return question_lst
# print(questions())
# print("Status::Ok")
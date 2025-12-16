import re
import csv


#Все слова(комбинации) в которых есть дефис
# 1 [А-Яа-я0-9]+ все буквы русского алфавита и цифры в любом количестве
# 2 [А-Яа-я0-9]+-[А-Яа-я0-9]+ нужная нам комбинация для того чтобы найти все слова в которых есть дефис


#Вся информация в круглых скобках
# (.*?) - любой символ в любом количестве в круглфх скобках
# \(.*?\) экранирование круглых скобок

with open("task1-ru.txt", "r", encoding="utf-8") as file:
    file = file.read()
    words_with_dash = re.findall(r"[А-Яа-я0-9]+-[А-Яа-я0-9]+", file)
    brackets_information = re.findall(r"\(.*?\)", file)
print("Все слова с дефисом: \n", words_with_dash)
print("Информация в круглых скобках: \n", brackets_information)


#Все ссылки в домене .com
# [^,"]*? - любые символы в любом количестве кроме , и " (т.к эти символы сбивают и в ссылках не содержатся)
# https[^,"]*?.com\b - любые ссылки в нужном домене
# https?[^,"]*?\.com\b - экранирование точки 

with open("task2.html", "r", encoding="utf-8") as file:
    file = file.read()
    links_with_com = re.findall(r'https[^,"]*?\.com', file)
print("Все ссылки в домене .com: \n", set(links_with_com))



with open("task3.txt", "r") as file:
    file = file.read()
    #регулярное выражение для почты - строка содержащая в себе @ но не пробел
    emails = re.findall(r"([^ ]*?@.*?)\s", file)
    #регулярное выражение для фамилии - строка содержащая в себе заглавную букву
    surnames = re.findall(r"([A-Z].*?)\s", file)
    #регулярное выражение для сайта - строка содержащая в себе http
    sites = re.findall(r"(http.*?)\s", file)
    #регулярное выражение для даты - строка содержащая в себе цифры
    #в заданном порядке
    #после каждой строки идет пробел чтобы отделить ее от других
    dates = re.findall(r"(\d{4}.\d{2}.\d{2})\s", file)

table_rows = [["id", "surname", "email", "date of registration", "site"]]
for i in range(len(emails)):
    row = []
    row.append(str(i + 1))
    row.append(surnames[i])
    row.append(emails[i])
    row.append(dates[i])
    row.append(sites[i])
    table_rows.append(row)

with open("res_table.csv", "w",newline="", encoding="utf-8") as table:
    writer = csv.writer(table)
    writer.writerows(table_rows)



    



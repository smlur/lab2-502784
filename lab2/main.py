import csv
import random


def long_name_count(books):
    books.seek(0) #читает файл с первого байта
    reader = csv.reader(books, delimiter=";")
    count = 0
    for line in reader:
        if len(line[1]) > 30:
            count += 1
    print(f"Количество записей, название книг в которых длиннее 30 символов: {count}")


def book_selection(books, author):
    books.seek(0)
    reader = csv.reader(books, delimiter=";")
    book_list = set()
    for line in reader:
        if (author.lower() == line[3].lower() or\
             author == line[4].lower()) and float(line[7]) < 200:
            book_list.add(line[1])
    if len(book_list) > 0:
        print(f"{author.title()}, список книг дешевле 200р:")
        for book in book_list:
            print(book, "| ", end="")
    else:
        print("Упс...Ничего не нашли")


def random_books_file(books):
    books.seek(0)
    reader = csv.reader(books, delimiter=";")
    notes_list = list(reader)
    #print(notes_list[:20])
    book_nums = random.sample([j for j in range(1, 9409)], 20)
    #print(book_nums)
    file = open("books_sample.txt", "w")
    for i, name in enumerate(book_nums, 1):
        file.write(f"{i} {notes_list[name][3]}. {notes_list[name][1]} - {notes_list[name][7]}р\n")
    file.close()


 
if __name__ == "__main__":  
    with open("books.csv") as books:
        long_name_count(books)
        book_selection(books, input("Введите имя автора: "))
        random_books_file(books)
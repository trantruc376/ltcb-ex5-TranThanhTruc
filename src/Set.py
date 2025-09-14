#1.Write a Python program to find the maximum and minimum values in a set.
s = {3, 1, 9, 5, 7}
print("Max:", max(s))
print("Min:", min(s))

#2.Write a Python program to check if a given value is present in a set or not.
s = {10, 20, 30, 40}
x = int(input("Nhập giá trị cần kiểm tra: "))
print(f"{x} {'có' if x in s else 'không'} trong tập {s}")

#3.Write a Python program to check if two given sets have no elements in common.
a = {1, 2, 3}
b = {4, 5}
print("Hai tập không giao nhau?:", a.isdisjoint(b))  # True nếu không có phần tử chung

#4.Write a Python program to find all the unique words and count the frequency of occurrence from a given list of strings. Use Python set data type.
import re

sentences = [
    "The quick brown fox jumps over the lazy dog",
    "The quick brown fox is quick"
]

# Tách từ, đưa về chữ thường
words = re.findall(r"\w+", " ".join(sentences).lower())

# Tập các từ duy nhất
unique_words = set(words)
print("Unique words:", unique_words)

# Đếm tần suất mỗi từ (dựa trên tập duy nhất)
freq = {w: words.count(w) for w in unique_words}
print("Frequencies:", freq)

#5.Given two sets of numbers, write a Python program to find the missing numbers in the second set as compared to the first and vice versa. Use the Python set.
A = {1, 2, 3, 5, 7}
B = {2, 3, 4, 6}

missing_in_B = A - B   # có ở A nhưng không có ở B
missing_in_A = B - A   # có ở B nhưng không có ở A

print("Thiếu trong B so với A:", missing_in_B)
print("Thiếu trong A so với B:", missing_in_A)


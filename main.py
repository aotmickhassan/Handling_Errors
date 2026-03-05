# # FileNotFoundError:
# try:
#     file=open("a.txt")
#     mydict={"key":"value"}
#     print(mydict["key"])
# except FileNotFoundError:
#     file=open("a.txt","w")
#     file.write("Something")
# except KeyError as error:
#     print(f"Key {error} not found.")
# else:
#     content=file.read()
#     print(content)
# finally:
#     # raise KeyError
#     file.close()
#     print("File was closed.")
#     raise TypeError("Custom made error")


# height=float(input("Height: "))
# weight=int(input("Weight: "))
#
# if height>3:
#     raise ValueError("Human height shouldn't be over 3 meters.")
#
# bmi=weight/height**2
# print(bmi)

# # Exercse 1:
# fruits = ["Apple", "Pear", "Orange"]
# # Catch the exception and make sure the code runs without crashing.
# def make_pie(index):
#     try:
#         fruit = fruits[index]
#     except IndexError:
#         print("Fruit Pie")
#     else:
#         print(fruit + " pie")
#
# make_pie(4)


# # Exercse 2:
# facebook_posts = [
#     {'Likes': 21, 'Comments': 2},
#     {'Likes': 13, 'Comments': 2, 'Shares': 1},
#     {'Likes': 33, 'Comments': 8, 'Shares': 3},
#     {'Comments': 4, 'Shares': 2},
#     {'Comments': 1, 'Shares': 1},
#     {'Likes': 19, 'Comments': 3}
# ]
# def count_likes(posts):
#     total_likes = 0
#     for post in posts:
#         try:
#             total_likes = total_likes + post['Likes']
#             # total_likes = total_likes + post.get('Likes', 0)
#         except KeyError as error:
#             # pass
#             print(f"Key {error} not found in {post}")
#     return total_likes
#
# count_likes(facebook_posts)

# FileNotFoundError:
# with open("a.txt") as file:
#     file.read()

# KeyError:
# my_dict = {"name": "Alice"}
# print(my_dict["age"])

# IndexError:
# my_list = [1, 2, 3]
# print(my_list[10])

# TypeError:
# result = "hello"
# print(result + 5)

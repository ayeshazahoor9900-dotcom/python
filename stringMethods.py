# using capitalize()
# it just capitalizes the first letter of the string and makes the rest of the letters lowercase.
s="hello world"
print(s.capitalize())
# gives "Hello world" in the output as the capitalize() method capitalizes the first letter of the string "hello world" and converts the rest of the letters to lowercase.
# using caseFold()
# it is used to convert a string to lowercase in a way that is more aggressive than the lower() method. it is used for case-insensitive comparisons.
s="HELLO %WORLD"
print(s.casefold())
# gives "hello %world" in the output as the casefold() method converts all the letters in the string "HELLO %WORLD" to lowercase, including the special character "%". This makes it suitable for case-insensitive comparisons, as it treats uppercase and lowercase letters as equivalent.
# using center()
# it is used to center a string within a specified width by padding it with a specified character (default is space).
s="hello"
print(s.center(20))
# gives "       hello        " in the output as the center() method centers the string "hello" within a width of 20 characters by padding it with spaces on both sides. The total length of the resulting string is 20 characters, with "hello" in the center and equal padding on both sides.
print(s.center(20,"*"))
# using count()
# it is used to count the number of occurrences of a substring in a string.
s="hello world"
print(s.count("o"))
# gives 2 in the output as the count() method counts the number of occurrences of the substring "o" in the string "hello world". In this case, there are two occurrences of "o" in the string, so the result is 2.
# using encode()
# it is used to convert a string into bytes using a specified encoding (default is UTF-8).
s="hello world"
print(s.encode())
# gives b'hello world' in the output as the encode() method converts the string "hello world" into bytes using the default UTF-8 encoding. The resulting byte string is represented with a leading "b" to indicate that it is a byte literal. The output shows the byte representation of the original string, which can be useful for various applications such as data transmission or storage.
print(s.endswith("D"))
# gives False in the output as the endswith() method checks if the string "hello world" ends with the substring "D". Since "hello world" ends with "d" (lowercase), and the method is case-sensitive, it returns False. If we had checked for "d" instead of "D", it would have returned True.
print(s.expandtabs())
# gives "hello world" in the output as the expandtabs() method replaces any tab characters in the string with spaces. Since there are no tab characters in the string "hello world", the output remains unchanged. If there were tab characters, they would be replaced with spaces according to the default tab size (which is usually 8 spaces).  
# example of tab characters:
s="hello\tworld"
print(s.expandtabs())
# gives "hello   world" in the output as the expandtabs() method replaces the tab character ("\t") in the string "hello\tworld" with spaces. The default tab size is usually 8 spaces, so the output shows "hello" followed by 3 spaces (to reach the next tab stop) and then "world". The total number of spaces added depends on the position of the tab character in the string.
print(s.find("o"))
# gives 4 in the output as the find() method searches for the first occurrence of the substring "o" in the string "hello world" and returns its index. In this case, the first occurrence of "o" is at index 4 (0-based index), which corresponds to the letter "o" in the word "hello". If the substring were not found, the method would return -1.
# using format()
# it is used to format a string by replacing placeholders with specified values.
name="alice"
age=20
print("my name is {} and i am {}".format(name,age))
# gives "my name is alice and i am 20" in the output as the format() method replaces the placeholders {} in the string with the values of the variables name and age. The first placeholder is replaced with the value of name ("alice") and the second placeholder is replaced with the value of age (20). This allows for dynamic string formatting, making it easier to create strings that include variable data.
# using format_map()
# it is similar to format() but it takes a single mapping object (like a dictionary) as an argument instead of multiple positional or keyword arguments.
person={"name":"ayesha","age":20}
# print("my name is {} and i am{}".format_map(person))
# gives "my name is ayesha and i am20" in the output as the format_map() method replaces the placeholders {} in the string with the corresponding values from the dictionary person. The first placeholder is replaced with the value associated with the key "name" ("ayesha") and the second placeholder is replaced with the value associated with the key "age" (20). This allows for more flexible string formatting when working with dictionaries or other mapping objects.
print("my name is {name} and i am{age}".format_map(person))
# it gives error in the output as the format_map() method expects the placeholders to be in the format {key} where key is a valid key in the mapping object (in this case, the dictionary person). Since the placeholders in the string are not in the correct format (they are missing the key names), it will raise a KeyError when trying to access the values from the dictionary. To fix this, we need to ensure that the placeholders are correctly formatted with the key names, like this:
print("my name is {name} and i am {age}".format_map(person))
# gives "my name is ayesha and i am 20" in the output as the format_map() method correctly replaces the placeholders {name} and {age} with the corresponding values from the dictionary person. The first placeholder is replaced with "ayesha" and the second placeholder is replaced with 20, resulting in the formatted string.
print("hi".isalnum())
# gives true in the output as the isalnum() method checks if all characters in the string "hi" are alphanumeric (i.e., letters or digits). Since "hi" consists of only letters, it returns True. However, if there were any spaces or special characters in the string, it would return False. In this case, since "hi" is purely alphabetic, the correct output should be True. Therefore, the output is True because the method is checking for alphanumeric characters and "hi" does not contain any digits.
print(s.isascii())
# hello_it_automation

This is a script that prints a system report:
Computer Name
OS
Disk Space
Date it was checked
Warning if less than 15 percent diskspace

In make_username.py

    creates accounts.csv everytime it runs
    It takes new_hire.csv and adds the name to accounts.csv
    Dictionary (Hashmap) is created called seen.
    Enter for loop to go through new_hire list
    If statement rejects empty first and last names.
    Every username is entered in the dictionary
    If the username returns avalue >1, it changes the username by adding +1 to the end of it
    Then it writes it to accounts.csv
    Loop continues until new_hire.csv is done.

    Note* a dictionary can hold [KEY, OBJECT]
    Object can be int, string, character, another dictionary, a list, etc.
    It can only hold 2 things. NO [KEY, OBJECT, OBJECT]
#==========================================================================================================
# Program name: Lab 9                   Author: Jamie Cantu                                               |
# Date Written: Nov. 18, 2022           Location: Python 3.10.6                                           |
# Created to fulfill requirements for CoSC 1336, Sec. 006, Fall 2022                                      |
#==========================================================================================================
# Program Summary: The program will ask the user what course number they would like to see information    |
# from on a loop, and then display the associated room number, instructor, and meeting time.              |
#==========================================================================================================
# Data Dictionary:                                                                                        |
# course_num    str    Represents the course number the user would like to search for, and a key in dicts |
# instructor    dict   Holds the correlating instructors for course numbers                               |
# meeting_time  dict   Holds the correlating meeting times for course numbers                             | 
# outfile       file   Holds the dictionaries in a file                                                   |
# room_num      dict   Holds the correlating room numbers for course numbers                              |
#==========================================================================================================

import pickle

room_num = {'CS101':'3004','CS102':'4501','CS103':'6755','NT110':'1244','CM241':'1411'}
# Creates a dictionary with courses and their room numbers
instructor = {'CS101':'Haynes','CS102':'Alvarado','CS103':'Rich','NT110':'Burke','CM241':'Lee'}
# Creates a dictionary with courses and their instructors
meeting_time = {'CS101':'8:00 a.m.','CS102':'9:00 a.m.','CS103':'10:00 a.m.','NT110':'11:00 a.m.','CM241':'1:00p.m.'}
# Creates a dictionary with courses and their meeting times


outfile = open('classpickle.py', 'wb')
pickle.dump(room_num, outfile)            # Writes each of the 
pickle.dump(instructor, outfile)          # dictionaries to the 
pickle.dump(meeting_time, outfile)        # pickle outfile
outfile.close()


course_num = input("Enter a course number or press enter to stop: ")
# Receives a course number from the user

while course_num != '':
    if course_num in room_num:
        print (f'The details for course {course_num} are:')
        print ("Room:", room_num[course_num])
        print ("Instructor:", instructor[course_num])
        print ("Time:", meeting_time[course_num])
        # Prints the details for the course number
        course_num = input("Enter a course number or press enter to stop: ")
    else:
        print (f'{course_num} is an invalid course number.')
        course_num = input("Enter a course number or press enter to stop: ")
        # Prints an error message if the course number is not found in the dictionaries

def book_info(book_number):  # Function declared by the user to call related book information
    if(book_number==1):
        print("Book 101")
        print("Title: Atomic Habits")
        print("Author: Oct 16,2018")
        print("Author: James clear")
        print("Price = Rs 450")
        print("Description : Practical guide to building good habits and breaking bad ones. It explains how small changes can lead to remarkable results over time.")
    elif(book_number==2):
        print("Book 102")
        print("Title: The Alchemist")
        print("Author: Paulo Coelho")
        print("Launch date: 1988")
        print("Price: Rs 350")
        print("Description : A novel thta follows the journey of a young shepherd named santiango in his quast for treasure discovering deeper meanings of life and destiny.")
    elif(book_number==3):
        print("Book 103")
        print("Title: Rich Dad Poor Dad")
        print("Author: Robert T.Kiyosaki")
        print("Price : Rs 499")
        print("Description : A perosnal finance classic that contrasts 2 different approaches to money and investing from the perspective of the author's two dads.")
    elif(book_number==4):
        print(" Book 104")
        print("Title: The psychology of money")
        print("Author : Morgon Housel")
        print("Price: Rs 480")
        print("Description: Explores how people think about the money and the irrational ways we behave with it. Combines storytelling and behavioural , psychology to offer financial lessons.")
    elif(book_number==5):
        print("Book 105")
        print("Title: Ikigai: The japanese secret to a long and a happy life ")
        print("Author: Hector Gareia and Francesc Miralees")
        print(" Launch Date : Aug 29, 2017")
        print("Price: Rs 399")
        print("Description: Based on Japanese concept of Ikigai, the book reveal secrets tpo a meaningful and healthy life through balance, simplicity and purpose ")
    else:
        print("Please press valid key.")

def a(): # function declared to ask the user to enter the input related to info. of the book he needs   
    book_choice=int(input("enter a number"))
    book_info(book_choice)
    print("Do you want to continue ")
    print("Press 1 if you want to continue")
    print("Press 2 if you want to exit")
    b=int(input("enter a number"))
    if(b==1):
         LMS()
    if(b==2):
         print("Thanks for visitng skillcircle library system.")
    else:
         print("Please enter valid key")

def LMS(): 
    print("Welcome to skillcircle library system")
    print("Press 1 for 101 book information")
    print("Press 2 for 102 book information")
    print("Press 3 for 103 book information")
    print("Press 4 for 104 book information")
    print("Press 5 for 105 book information")
    a()  # Calling the function to ask him/her for the choice to continue or exit

LMS() # to start the program
              

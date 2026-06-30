"""
Tsak No.2
"""
print("Welcom To FCB Company")
matser_py = input("Are You Proficient In Python \'yes or no\'?: ").lower().strip()
experience = int(input("How Many Project Or How Many Years Of Experience Do You Have?: ").strip())
degree = input("Do You Have A Computer Science Or A Bootcamp Degree \'yes or no\'?: ").strip().lower()

if matser_py == "yes" and (experience >= 2 or degree == "yes"):
    print("Congratulations, You Are Accepted To The Next Step Of Interviewing")
else:
    print("Sorry! Your Qualifications Don't Match The Job Requirements")

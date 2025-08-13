from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
import random

#Setup ChromeDriver path
service = Service("/Users/yash/Downloads/Projects/InstagramBot/Final/chromedriver")
ibot = webdriver.Chrome(service=service)
ibot.implicitly_wait(2)

def login():
    ibot.get('https://www.instagram.com/')
    sleep(3)
    with open("username.txt", "r") as username_file, open("password.txt", "r") as password_file:
        unm = username_file.read().strip()
        passw = password_file.read().strip()
    
    ibot.find_element(By.XPATH, "//*[@id='loginForm']/div/div[1]/div/label/input").send_keys(unm)
    ibot.find_element(By.XPATH, "//*[@id='loginForm']/div/div[2]/div/label/input").send_keys(passw + Keys.ENTER)
    sleep(3)

    
    # Save login info "Not Now" button
    try:
        ibot.find_element(By.XPATH, "//*[@id='mount_0_0_FX']/div/div/div/div[2]/div/div/div[1]/div[1]/div[1]/section/main/div/div/div/div/div").click()
    except:
        pass
    
    sleep(4)

    # Notifications "Not Now" button
    try:
        ibot.find_element(By.XPATH, "//button[text()='Not Now']").click()
    except:
        pass

def Dir_msg():
    messages = ["Kasa kai Bhava", "Hey Buddy", "Hello Man", "Hi from studybot", "Hope you are doing well", "Have a good day"]
    
    usernames_list = []
    with open("usernames.txt") as f:
        usernames_list = [line.strip() for line in f]

    ibot.find_element(By.XPATH, "//a[contains(@href, '/direct/inbox/')]").click()
    for username in usernames_list:
        msg = random.choice(messages)
        sleep(2)
        
        # Click on the "New Message" button
        ibot.find_element(By.XPATH, "//button[text()='New Message']").click()
        sleep(2)
        
        # Enter username in search field
        ibot.find_element(By.XPATH, "//input[@name='queryBox']").send_keys(username + Keys.RETURN)
        sleep(2)

        # Select the user from search results
        ibot.find_element(By.XPATH, "//button[contains(text(), 'Next')]").click()
        sleep(2)
        
        # Send message
        ibot.find_element(By.XPATH, "//textarea[@placeholder='Message...']").send_keys(msg + Keys.RETURN)
        sleep(2)

def Follow(username):
    url = f'https://www.instagram.com/{username}/'
    ibot.get(url)
    sleep(2)
    try:
        ibot.find_element(By.XPATH, "//button[text()='Follow']").click()
    except:
        pass
    sleep(2)

def Unfollow(username):
    url = f'https://www.instagram.com/{username}/'
    ibot.get(url)
    sleep(2)
    try:
        ibot.find_element(By.XPATH, "//button[text()='Following']").click()
        sleep(1)
        ibot.find_element(By.XPATH, "//button[text()='Unfollow']").click()
    except:
        pass
    sleep(2)

def comment(username, amount):
    comments = ["Nice post man", "Keep it up", "Keep posting", "You are awesome", "I am amazed", "Good work"]
    url = f'https://www.instagram.com/{username}/'
    ibot.get(url)
    sleep(2)
    ibot.find_element(By.CLASS_NAME, 'v1Nh3').click()
    for _ in range(amount):
        sleep(2)
        ibot.find_element(By.CLASS_NAME, 'RxpZH').click()
        sleep(2)
        comment_text = random.choice(comments)
        ibot.find_element(By.XPATH, "//textarea[@placeholder='Add a comment…']").send_keys(comment_text)
        ibot.find_element(By.XPATH, "//button[@type='submit']").click()
        sleep(2)
        ibot.find_element(By.CLASS_NAME, 'coreSpriteRightPaginationArrow').click()
        sleep(2)

def like_hashtag(hashT, amount):
    ibot.get(f'https://www.instagram.com/explore/tags/{hashT}/')
    ibot.find_element(By.CLASS_NAME, 'v1Nh3').click()
    for _ in range(amount):
        sleep(1)
        ibot.find_element(By.CLASS_NAME, 'fr66n').click()
        sleep(2)
        ibot.find_element(By.CLASS_NAME, 'coreSpriteRightPaginationArrow').click()
        sleep(1)

def like_username(username, amount):
    url = f'https://www.instagram.com/{username}/'
    ibot.get(url)
    ibot.find_element(By.CLASS_NAME, 'v1Nh3').click()
    for _ in range(amount):
        sleep(1)
        ibot.find_element(By.CLASS_NAME, 'fr66n').click()
        sleep(2)
        ibot.find_element(By.CLASS_NAME, 'coreSpriteRightPaginationArrow').click()
        sleep(1)

def homepage():
    ibot.get('https://www.instagram.com/')
    sleep(2)

def LogOut():
    ibot.find_element(By.XPATH, "//img[@alt='Profile']").click()
    sleep(1)
    ibot.find_element(By.XPATH, "//div[text()='Log Out']").click()

# Main
login()
while True:
    print("""\n\t\tSELECT FROM GIVEN CHOICES
            \t\t1 --> Like by Hashtag
            \t\t2 --> Like by Username
            \t\t3 --> Follow
            \t\t4 --> Unfollow
            \t\t5 --> Comment
            \t\t6 --> Direct Message
            \t\t7 --> Exit
            """)
    choice = int(input("\nEnter Choice : "))
    if choice == 1:
        hashtag = input("Enter hashtag : ")
        num_posts = int(input("Enter number of posts to like : "))
        homepage()
        like_hashtag(hashtag, num_posts)
    elif choice == 2:
        usernm = input("Enter Username to like posts: ")
        num_posts = int(input("Enter number of posts to like : "))
        homepage()
        like_username(usernm, num_posts)
    elif choice == 3:
        usernm = input("Enter Username to follow : ")
        homepage()
        Follow(usernm)
    elif choice == 4:
        usernm = input("Enter Username to unfollow : ")
        homepage()
        Unfollow(usernm)
    elif choice == 5:
        usernm = input("Enter Username to comment on posts : ")
        num_posts = int(input("Enter number of posts to comment : "))
        homepage()
        comment(usernm, num_posts)
    elif choice == 6:
        homepage()
        Dir_msg()
    elif choice == 7:
        homepage()
        LogOut()
        sleep(2)
        break
    else:
        print("WRONG CHOICE")

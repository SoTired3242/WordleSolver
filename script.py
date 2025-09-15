'''

lets think

open infinite wordle
plug in 5 words all with diff letters for the max amount of info
plug info into wordle calc and then grab the most common word and put it in
win


plug in 2 words that have the most common letters / letters are in most common positions (eg crane, bound)
go to wordle calc, plug in relevant info and grab the word it says is most common
plug it in, if success then win if not success then try 2 more words
now plug all info into wordle calc and put the word it spits out into the thing
win


open wordle on a human browser thru pyautogui
plug in the 5 magic words (quick, brown, jumps, 2 more)
scrape the html of the site, all divs with the absent or "correctly placed" or whatever tag are for sure easy to deal with
idk how to deal with the correct position ones, the website i chose makes it really hard to detect the exact position of the correct letters
!! https://wordleinfinite.org/ has the words divided by class, there are divs for each row and then divs for each letter. We can tell if the
letter is correct based on the div (correct present absent) and we can tell the position based on the animation delay that each letter has
(eg 0 means first letter, and 1400 means last)

at the end of entering the five magic words scrape the page, go thru all the divs with the class of first-second-third-fourth-fifth
letter correct and save them to vars
go thru all the ones that are present and save them to vars (dont need to check for overlap since no letters are repeating in the first
place)

go thru all the absent ones and save them thru vars

using selenium open up the wordle solver, enter in the relevant info, grab the answer and save it, then dip
enter that into the current wordle state, win

just make it repeat



from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/web/web-form.html")

title = driver.title

driver.implicitly_wait(0.5)

text_box = driver.find_element(by=By.NAME, value="my-text")
submit_button = driver.find_element(by=By.CSS_SELECTOR, value="button")

text_box.send_keys("Selenium")
submit_button.click()

message = driver.find_element(by=By.ID, value="message")
text = message.text

driver.quit()

'''
# magic five according to https://www.reddit.com/r/wordle/comments/t28x8u/five_5letter_words_that_all_contain_entirely/:
# WALTZ VIBEX CHUNK FJORD GYMPS
# (648, 380)
from pynput import keyboard
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import pyautogui
import time
import keyboard

def checkGameEnd():
    if pyautogui.pixel(585,677) == (37, 99, 235):
        return True


def startGame():
    pyautogui.click(646, 393)
    pyautogui.click(663, 180)
    pyautogui.click(589, 621)




magicwords = ["waltz","vibex","chunk","fjord","gymps"]
r_options = Options()
r_options.add_experimental_option('detach', True)
driver = webdriver.Chrome(options=r_options)
actions = ActionChains(driver)
driver.get("https://wordleinfinite.org/")
pyautogui.click(648,380)
def maingame():
    for i in range (0,len(magicwords)):
        pyautogui.typewrite(magicwords[i])
        pyautogui.click(636, 286)
        keyboard.press_and_release('enter')
        # locate end screen (in case the words we entered are the winners)
        if checkGameEnd():
            break
            startGame()
            maingame()
    # Get the HTML source code of the page
    #html_source = driver.page_source

maingame()

'''
sequence to start a new game:
Mouse clicked at (646, 393)
Mouse clicked at (663, 180)
Mouse clicked at (589, 621)

coords to check color for and the rgb val for ending of game:
Mouse clicked at (585, 677)
(37, 99, 235)

'''

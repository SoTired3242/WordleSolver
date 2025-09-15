import pyautogui
from PIL import Image
import pytesseract
from pynput.mouse import Button, Controller
import time
import keyboard


def newGame():
    time.sleep(3)
    pyautogui.click(1124, 394)
    time.sleep(0.51)
    pyautogui.click(1651, 151)
    time.sleep(0.51)
    pyautogui.click(1083, 607)

def checkGameEnd():
    if pyautogui.pixel(832,670) == (37, 99, 235):
        return True


pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
ezwords = ['waltz','vibex','chunk','fjord','gymps']
mouse = Controller()


time.sleep(1)

for i in range(0,15):
    #make sure to put these ones in loop if you want to run code more than once, redefining them is important
    magicwords = [['w','a','l','t','z'],['v','i','b','e','x'],['c','h','u','n','k'],['f','j','o','r','d'],['g','y','m','p','s']]
    correctletters = ['space','space','space','space','space']
    presentletters = ['space','space','space','space','space']
    backuppresent = ['space','space','space','space','space']
    backuppresent2 = ['space','space','space','space','space']
    alphabetlist = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
     'n', 'o', 'p', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    # WALTZ VIBEX CHUNK FJORD GYMPS
    #pyautogui.screenshot(r"C:\Users\divmi\OneDrive\Desktop\Coding Projects\WordleSolverTry2\screenshotplz.png")
    #sstext = pytesseract.image_to_string(Image.open('screenshotplz.png'), lang='eng')
    #print(sstext)
    # https://wordlesolver.pro/ use this wordle solver, use pixel vals and save top result to a notepad
    # screen shot the screen, if the words LOAD MORE are found on there click in certain positiosn

    for i in range (0,5):
        pyautogui.typewrite(ezwords[i])
        keyboard.press_and_release('enter')
        if checkGameEnd():
            print("yo somethings up brochacho")
            break

    time.sleep(2.5)

    for i in range (0,5):
        for j in range (0,5):
            pyautogui.moveTo(794+(68*(i)), 220+(68*j))
            if pyautogui.pixel(794+(68*(i)), 220+(68*j)) == (64,64,64):
                continue
            elif pyautogui.pixel(794+(68*(i)), 220+(68*j)) == (234,179,8):
                #yo its yello do somethhing you friggin monkey
                print(magicwords[j][i]+" is yellow")
                if presentletters[i] == 'space':
                    presentletters[i] = (magicwords[j][i])
                else:
                    if backuppresent[i] == 'space':
                        backuppresent[i] = (magicwords[j][i])
                    else:
                        backuppresent2[i] = (magicwords[j][i])
            elif pyautogui.pixel(794+(68*(i)), 220+(68*j)) == (22,163,74):
                #yo its green do something you friggin monkey
                print(magicwords[j][i] + " is green")
                correctletters[i] = (magicwords[j][i])

    print(correctletters)
    print(presentletters)
    print(backuppresent)
    print(backuppresent2)

    keyboard.press_and_release('ctrl+t')
    pyautogui.typewrite('https://wordlesolver.pro/')
    keyboard.press_and_release('enter')

    time.sleep(2)

    for l in range (0,len(correctletters)):
        if correctletters[l] == 'space':
            keyboard.press_and_release('tab')
            time.sleep(0.5)
        else:
            pyautogui.typewrite(correctletters[l])
            time.sleep(0.1)

    for l in range (0,len(presentletters)):
        if presentletters[l] == 'space':
            keyboard.press_and_release('tab')
            time.sleep(0.5)
        else:
            pyautogui.typewrite(presentletters[l])
            time.sleep(0.1)

    for l in range (0,len(backuppresent)):
        if backuppresent[l] == 'space':
            keyboard.press_and_release('tab')
            time.sleep(0.5)
        else:
            pyautogui.typewrite(backuppresent[l])
            time.sleep(0.1)
    for l in range (0,len(backuppresent2)):
        if backuppresent2[l] == 'space':
            keyboard.press_and_release('tab')
            time.sleep(0.5)
        else:
            pyautogui.typewrite(backuppresent2[l])
            time.sleep(0.1)
    alist1 = [x for x in alphabetlist if x not in correctletters]
    alist2 = [x for x in alist1 if x not in presentletters]
    alist3 = [x for x in alist2 if x not in backuppresent]
    alist4 = [x for x in alist3 if x not in backuppresent2]
    print(alist4)
    for l in range(0,len(alist4)):
        pyautogui.typewrite(alist4[l])
        time.sleep(0.1)

    pyautogui.click((696, 858))
    pyautogui.scroll(-160)
    pyautogui.click(627, 660)
    time.sleep(0.3)
    pyautogui.click(1005, 679)

    #wordss = pyautogui.screenshot(471,676,570,703)
    wordss = pyautogui.screenshot(region=(471,676,100,30))
    wordss.save(r"C:\Users\divmi\OneDrive\Desktop\Coding Projects\WordleSolverTry2\screenshotplz.png")
    sstext = pytesseract.image_to_string(Image.open('screenshotplz.png'), lang='eng')
    print(sstext)
    keyboard.press_and_release('ctrl+w')
    pyautogui.typewrite(sstext,interval=0.1)
    keyboard.press_and_release('enter')
    for i in range(0,5):
        keyboard.press_and_release('backspace')
    pyautogui.typewrite('water', interval=0.01)
    keyboard.press_and_release('enter')
    time.sleep(3)
    newGame()
    #spacespace l e space
    #w space o t space


'''

screenshot screen, if LOAD MORE is detected do a certain string of actions to save the most likely otherwise
do a different string of actions to auto get it

if load more is detected do string of actions, take screenshot again
if WORD NOT is detected close the tab and type in water, check if there is a 
special way you need to restart game if you get it wrong

'''









































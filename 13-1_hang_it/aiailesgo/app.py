#https://api.dictionaryapi.dev/api/v2/entries/en/ + word
#https://random-words-api.kushcreates.com/api + ?
#category=
#words=
#firstletter=
#type=uppercase

HANGMANPICS = ['''
  +---+\n
  |   |\n
      |\n
      |\n
      |\n
      |\n
=========''', '''
  +---+\n
  |   |\n
  O   |\n
      |\n
      |\n
      |\n
=========''', '''
  +---+\n
  |   |\n
  O   |\n
  |   |\n\n
      |\n
      |\n
=========''', '''
  +---+\n
  |   |\n
  O   |\n
 /|   |\n
      |\n
      |\n
=========''', '''
  +---+\n
  |   |\n
  O   |\n
 /|\\  |\n
      |\n
      |\n
=========''', '''
  +---+\n
  |   |\n
  O   |\n
 /|\\  |\n
 /    |\n
      |\n
=========''', '''
  +---+\n
  |   |\n
  O   |\n
 /|\\  |\n
 / \\  |\n
      |\n
=========''']

import streamlit as st
import pandas as pd
from datetime import date

import string

import word_db
import word_api

ALPHABETS = list(string.ascii_lowercase)

BASE_DICTIONARY_API = "https://api.dictionaryapi.dev/api/v2/entries/en/"
BASE_WORD_API = "https://random-words-api.kushcreates.com/api"

if "initFlag" not in st.session_state:
   st.session_state.initFlag = True
   st.session_state.gameStart = False
   st.session_state.problem = []
   st.session_state.inputWords = {}
   st.session_state.inputKeys = []
   st.session_state.chance = 0
   st.session_state.canInputKeys = False
   st.session_state.saved = False
   word_db.init_db()

def guess_letter(findingLetter):
  if not st.session_state.canInputKeys:
     return
  if findingLetter not in st.session_state.inputWords:
      flag = 0
      for j in range(len(st.session_state.problem)):
          if not st.session_state.w['word'][i].isalpha():
             continue
          if st.session_state.w['word'][j] == findingLetter.upper() or st.session_state.w['word'][j] == findingLetter.lower():
            st.session_state.problem[j] = findingLetter
            flag = 1
      st.session_state.inputWords[findingLetter] = flag
      if flag == 0:
          st.session_state.chance -= 1
  st.rerun()

def show_buttons():
  cols1 = st.columns([1 for i in range(9)])
  cols2 = st.columns([1 for i in range(9)])
  cols3 = st.columns([1 for i in range(8)])
  if len(st.session_state.inputKeys) == 0:
     tmp = True
  else:
     tmp = False
  for i, col in enumerate(cols1):
    if chr(ord('A') + i) in st.session_state.inputWords:
      tttt = "primary"
    else:
      tttt = "secondary"
    with col:
        if tmp:
          st.session_state.inputKeys.append(st.button(chr(ord('A') + i), on_click=guess_letter, args=(chr(ord('A') + i),), key=i, type = tttt))
        else:
          st.session_state.inputKeys[i] = st.button(chr(ord('A') + i), on_click=guess_letter, args=(chr(ord('A') + i),), key=i, type = tttt)
  for i, col in enumerate(cols2):
    if chr(ord('A') + i + 9) in st.session_state.inputWords:
      tttt = "primary"
    else:
      tttt = "secondary"
    with col:
        if tmp:
          st.session_state.inputKeys.append(st.button(chr(ord('A') + i + 9), on_click=guess_letter, args=(chr(ord('A') + i + 9),), key=i + 9, type = tttt))
        else:
          st.session_state.inputKeys[i] = st.button(chr(ord('A') + i + 9), on_click=guess_letter, args=(chr(ord('A') + i + 9),), key=i + 9, type = tttt)
  for i, col in enumerate(cols3):
    if chr(ord('A') + i + 18) in st.session_state.inputWords:
      tttt = "primary"
    else:
      tttt = "secondary"
    with col:
        if tmp:
          st.session_state.inputKeys.append(st.button(chr(ord('A') + i + 18), on_click=guess_letter, args=(chr(ord('A') + i + 18),), key=i + 18, type = tttt))
        else:
          st.session_state.inputKeys[i] = st.button(chr(ord('A') + i + 18), on_click=guess_letter, args=(chr(ord('A') + i + 18),), key=i + 18, type = tttt)


def SaveGame(result):
  if st.session_state.saved:
     return
  else:
     st.session_state.saved = True
  word_db.save_game((st.session_state.w['word'], st.session_state.w['category'], st.session_state.w['word'][0], len(st.session_state.w['word']), result, st.session_state.chance))

try:
    st.title("Hang It!")

    if st.session_state.gameStart:
        tmps = ""
        for k in st.session_state.problem:
          if k == " ":
              tmps += "  "
          else:
              tmps += k
          tmps += " "
        # st.header(" ".join(st.session_state.problem))
        st.header(tmps)
        # st.header(st.session_state.w["word"])
        show_buttons()
        tt = 0
        for i in range(len(st.session_state.w['word'])):
           if not st.session_state.w['word'][i].isalpha():
              continue
           if st.session_state.w['word'][i] != st.session_state.problem[i].lower() and st.session_state.w['word'][i] != st.session_state.problem[i].upper():
              tt = 1
              break
        if not tt:
           st.header("Congrats! You Win!")
           st.session_state.canInputKeys = False
           SaveGame(1)
           if st.button("Try Again..?", key=999):
              st.session_state.gameStart = False
              st.rerun()
        if st.session_state.chance <= 0:
          st.header("You Lose..")
          st.header(f"The Word Was {st.session_state.w['word'].upper()}")
          SaveGame(0)
          if st.button("Try Again..?", key=9999):
            st.session_state.gameStart = False
            st.rerun()
        else:
          st.header(f"Chance Left: {st.session_state.chance}")
        st.code(HANGMANPICS[6 - st.session_state.chance])
    else:
      wordType = st.selectbox("Select Word Type.",
                              ["none", "wordle", "animals", "birds", "sports", "softwares", "companies", "brainrot", "pc_games", "console_games", "programming_languages"],
                              index=0)

      isRandom = st.checkbox("Pick a Word of a Random Length.")
      if not isRandom:
        words = st.number_input("Put How Long the Word Would Be.", 1, )
      else:
        words = -1

      noFirstLetter = st.checkbox("I Don't Want a Specific First Letter of the Word.")
      if not noFirstLetter:
          firstLetter = st.radio("Pick a Letter.", ALPHABETS, horizontal=True)
      else:
        firstLetter = "none"

      if st.button("Hang It!"):
          st.session_state.w = word_api.get_word(category= wordType, words= words, firstletter= firstLetter)
          print(st.session_state.w)
          if st.session_state.w != None:
            st.session_state.gameStart = True
            st.session_state.canInputKeys = True
            st.session_state.problem = []
            st.session_state.inputWords = {}
            st.session_state.inputKeys = []
            st.session_state.chance = 6
            st.session_state.saved = False
            for i in range(len(st.session_state.w["word"])):
              if not st.session_state.w['word'][i].isalpha():
                st.session_state.problem.append(st.session_state.w['word'][i])
              else:
                st.session_state.problem.append("_")
            # print(w)
            st.rerun()
          else:
            st.header("Couldn't Find a Word Matching the Conditions.")
            # if st.button("Try Again..?"):
            #   st.session_state.gameStart = False
            #   st.rerun()
      if st.button("My Games"):
        g = word_db.load_games()
        if g:
           g = [list(i) for i in g]
           for i in range(len(g)):
              g[i][5] = 'won' if g[i][5] else 'lost'
              g[i][6] = '-' if g[i][6] == 0 else str(g[i][6])
           print(g)
           st.divider()
           df = pd.DataFrame(g, columns=['game number', 'word', 'category', 'first letter', 'length', 'result', 'chance left'])
           st.dataframe(df, hide_index=True)
        else:
           st.error("Couldn't Load Games List.")
    ret = word_api.get_rest_api_data()
    aa = [(i['id'], i['title'], i['author']['name'], i['tags'][0], i['stats']['likes']) for i in ret]
    st.divider()
    dff = pd.DataFrame(aa, columns=['ID', 'TITLE', 'AUTHOR', 'TAG', 'LIKES'])
    st.dataframe(dff, hide_index = True)
except Exception as e:
    st.error(f"An Unexpected Error Occured.")
    print(f"에러 메시지: {e}")



# Multichoice answer boundarys
MULTICHOICE_OPTION_HIGHEST = 4
MULTICHOICE_OPTION_LOWEST = 1

# Activating while loops
quiz_use = True
answering = True
# Options to play again
play_again= 0
PLAY_AGAIN_YES = 1
PLAY_AGAIN_NO = 2

# Boundary for performance levels and calculating percentage score
EXCELLENCE_SCORE = 9
MERIT_SCORE = 7
ACHIEVED_SCORE = 5
TEN = 10

# Math class variables
maths_type = 0
MATH_11MA1 = 1
MATH_11MA2 = 2

# Science class variables
science_type = 0
SCIENCE_DOUBLE = 1
SCIENCE_GENERAL = 2

# Subject options
OPTION_ENGLISH = 1
OPTION_MATH = 2
OPTION_SCIENCE = 3
restart = 0

# Boundary of options
MATHS_TYPE_LOWEST = 1
MATHS_TYPE_HIGHEST = 2
SCIENCE_TYPE_LOWEST = 1
SCIENCE_TYPE_HIGHEST = 2
SUBJECT_BOUNDARY_LOWEST = 1
SUBJECT_BOUNDARY_HIGHEST = 3

# Subject quiz questions and answers
english_quiz = {
    "Question 1. WHAT IS A SIMILE?: " : "1",
    "Question 2. WHAT IS AN ADJECTIVE?: " : "4",
    "Question 3. What is PERSONIFICATION?: " : "1",
    "Question 4. WHAT IS A VERB?: " : "3",
    "Question 5. WHICH OPTION IS AN ABSTRACT NOUN?: " : "3",
    "Question 6. WHAT IS SYMBOLISM?: " : "2",
    "Question 7. WHAT IS ALLITERATION?: " : "4",
    "Question 8. WHAT IS REPITITION?: " : "1",
    "Question 9. WHAT IS LISTING?: " : "3",
    "Question 10. WHAT IS A HYPERBOLE?: " : "4",
}
ma1_quiz = {
    "Question 1. 2x + 3 = 11 find x: " : "4",
    "Question 2. 3(x + 2) = 15 find x: " : "3",
    "Question 3. 10x + 3 = 23 find x: " : "2",
    "Question 4. 4x + 4 = 3x + 6 find x: " : "2",
    "Question 5. 5(x - 2)= 3x + 6 find x: " : "8",
    "Question 6. 2x + 8 = x + 15 find x: " : "7",
    "Question 7. x^2 - 6x + 9 = 0 find x: " : "3",
    "Question 8. 2(x + 3) + 4 = 12 find x: " : "1",
    "Question 9. x^2 - 12x + 36 = 0 find x: ": "-6",
    "Question 10. x + 9 = 20 find x: " : "11"

}
ma2_quiz = {
    "Question 1. 4 x 3 = x find x: " : "12",
    "Question 2. 3^2 = x find x: " : "9",
    "Question 3. 6 x 7 = x find x: " : "42",
    "Question 4. 5^2 = x find x: " : "25",
    "Question 5. 48 / 6 = x find x: " : "8",
    "Question 6. 2^4 = x find x: " : "16",
    "Question 7. 225 / 15 = x find x: " : "15",
    "Question 8. 12 x 9 = x find x: " : "108",
    "Question 9. 5^3 - 100 = x find x: " : "25",
    "Question 10. 3^2 + 4^2 = x find x: " : "25",
}
double_science_quiz = {
    "Question 1. What is a consumer in biology?" : "2",
    "Question 2. Which nutrient is mainly used for energy?" : "2",
    "Question 3. What is the main function of proteins?" : "3",
    "Question 4. What is mechanical digestion?" : "2",
    "Question 5. What is chemical digestion?" : "4",
    "Question 6. Why do herbivores have flat molars?" : "1",
    "Question 7. What is the role of the Illeum?" : "2",
    "Question 8. Why does the small intestine have villi?" : "1",
    "Question 9. What is the role of bile?" : "4",
    "Question 10. Why do herbivores often have a longer digestive system than carnivores?" : "2",
}
general_science_quiz = {
    "Question 1. What is the symbol for Lithium and its common charge?" : "1",
    "Question 2. Which element has atomic number 8 and what charge does it form?" : "2",
    "Question 3. What is the symbol for Calcium and its charge?" : "2",
    "Question 4. Which element is a noble gas and what is its charge?" : "4",
    "Question 5. What is the symbol for Potassium and its charge?" : "3",
    "Question 6. Which element has atomic number 17 and what charge does it form?" : "1",
    "Question 7. What is the symbol for Aluminium and its charge?" : "1",
    "Question 8. Which element is a halogen and what charge does it form?" : "4",
    "Question 9. What is the symbol for Magnesium and its charge?" : "3",
    "Question 10. Which element has atomic number 20 and what charge does it form?" : "2",
}

# subjects multichoice options (makes it easier for user to input answer and reduces lines of code)
english_multichoice_1 = ["1. A comparison between two things using “like” or “as”", "1. A word that describes how an action is done", "1. Giving human qualities or actions to non-human things", "1. A comparison using “like” or “as”", "1. A noun that names a person, place, or thing", "1. A comparison using “like” or “as”", "1. Using exaggeration for effect", "1. The repeated use of words, phrases, or structures for effect", "1. Giving human qualities to non-human things", "1. A descriptive word that modifies a noun"]
english_multichoice_2 = ["2. Giving human qualities to non-human things", "2. A word that replaces a noun in a sentence", "2. A comparison using “like” or “as”", "2. A word that imitates a sound", "2. A word that shows action", "2. Using objects, colors, or events to represent ideas beyond the literal", "2. Listing items in a sentence", "2. A comparison using “like” or “as”", "2. The use of symbols to represent deeper meanings", "2. Using the same consonant sound repeatedly"]
english_multichoice_3 = ["3. An extreme exaggeration used for effect", "3. A word that shows an action or state of being", "3. A word that imitates a natural sound", "3. A word that shows an action, occurrence, or state of being",  "3. Something that names an idea, feeling, quality, or concept", "3. A word that imitates a sound", "3. Giving human qualities to non-human things", "3. A noun that names an idea or feeling", "3. Presenting a series of ideas, items, or phrases in order","3. Repeating words or phrases for effect"]
english_multichoice_4 = ["4. A direct comparison that says one thing is another", "4. A word that describes or gives more detail about a noun", "4. An extreme exaggeration used for effect", "4. An exaggeration for effect", "4. A descriptive word that modifies a noun", "4. Repeating words or phrases for emphasis", "4. The repetition of the same initial consonant sound in a series of words", "4. A word that imitates a sound", "4. Exaggerating for effect", "4. An extreme exaggeration used for emphasis or effect"]

double_science_multichoice_1 = ["1. An organism that makes its own food using sunlight", "1. Protein builds and repairs tissues", "1. They store long-term energy only", "1. The chemical breakdown of food by enzymes", "1. Breaking food using teeth", "1. To grind plant material effectively ", "1. To store undigested food", "1. To increase surface area for absorption ", "1. It breaks proteins into amino acids", "1. Meat takes longer to digest than plants" ]
double_science_multichoice_2 = ["2. An organism that gets energy by eating other organisms", "2. Carbohydrates provide a quick source of energy", "2. They speed up digestion directly", "2. The physical breakdown of food into smaller pieces", "2. Absorbing nutrience into cells", "2. To tear meat into pieces", "2. To absorb nutrients into the bloodstream ", "2. To slow down food movement only", "2. It absorbs nutrience into the blood", "2. Plant material is harder to break down and requires more time "]
double_science_multichoice_3 = ["3. An organism that only drinks water for survival", "3. Lipids only act as insulation", "3. They build and repair body tissues", "3. The absorption of nutrients into blood", "3. Moving food through the gut", "3. To inject venom into prey", "3. To produce waste materials", "3. To store digestive enzymes", "3. It digests carbohydrates directly", "3. Herbivores eat less food overall"]
double_science_multichoice_4 = ["4. An organism that breaks down dead material", "4. Vitamins are the main energy source", "4. They transport oxygen in the blood", "4. The movement of food through the body", "4. Breaking food down using enzymes ", "4. To absorb nutrients faster", "4. To break down food mechanically only", "4. To prevent digestion from occurring", "4. It emulsifies fats to increase surface area ", "4. Carnivores do not digest their food"]

general_science_multichoice_1 = ["1. Li, +1", "1. Nitrogen, -3", "1. Ca, +1", "1. Chlorine, -1", "1. P, +1", "1. Chlorine, -1 ", "1. Al, +3", "1. Neon, 0", "1. Mn, +2", "1. Potassium, +1"]
general_science_multichoice_2 = ["2. Li, +2", "2. Oxygen, -2 ", "2. Ca, +2 ", "2. Argon, +1", "2. K, +2", "2. Chlorine, +1", "2. Al, +2", "2. Sodium, +1", "2. Mg, +1", "2. Calcium, +2 "]
general_science_multichoice_3 = ["3. L, +1", "3. Oxygen, +2", "3. C, +2", "3. Oxygen, -2", "3. K, +1", "3. Argon, 0", "3. A, +3", "3. Magnesium, +2", "3. Mg, +2", "3. Argon, 0"]
general_science_multichoice_4 = ["4. Li, -1", "4. Fluorine, -1", "4. Ca, -2", "4. Neon, 0 ", "4. Po, +1", "4. Sulfur, -2", "4. Al, -3", "4. Fluorine, -1", "4. Mg, -2", "4. Chlorine, -1"]

# Controls whether the main quiz loop keeps running
while quiz_use:
    i = 0
    score = 0
    restart_or_exit = True
    try:    
        subject = int(input("WHAT WOULD YOU LIKE TO BE QUIZZED ON?\n1. ENGLISH\n2. MATHS\n3. SCIENCE\n"))

    except ValueError:
        print("PLEASE ENTER EITHER 1, 2 OR 3")
        continue

    if (subject < SUBJECT_BOUNDARY_LOWEST) or (subject > SUBJECT_BOUNDARY_HIGHEST):
        print("PLEASE ENTER EITHER 1, 2 OR 3")
        continue

    # Choosing math level to ensure relevency to user
    while subject == OPTION_MATH:
        try:
            maths_type = int(input("WHAT MATHS CLASS ARE YOU IN ?\n1. 11MA1\n2. 11MA2\n"))
        except ValueError:
            print("PLEASE ENTER EITHER 1 OR 2")
            continue
    
        if (maths_type > MATHS_TYPE_HIGHEST) or (maths_type < MATHS_TYPE_LOWEST):
            print("PLEASE ENTER EITHER 1 OR 2")
            continue
        else:
            break
    
    # Choosing science class to ensure relevency to user
    while subject == OPTION_SCIENCE:
        try:
            science_type = int(input("WHAT SCIENCE WOULD YOU LIKE TO STUDY?\n1. 11SD1\n2. 11SI1\n"))
        except ValueError:
            print("PLEASE ENTER EITHER 1 OR 2")
            continue
    
        if (science_type > SCIENCE_TYPE_HIGHEST) or (science_type < SCIENCE_TYPE_LOWEST):
            print("PLEASE ENTER EITHER 1 OR 2")
            continue
        else:
            break
    
    # Assigning inputted values to variables to increase efficiency
    if subject == OPTION_ENGLISH:
        quiz = english_quiz
        multichoice_1 = english_multichoice_1
        multichoice_2 = english_multichoice_2
        multichoice_3 = english_multichoice_3
        multichoice_4 = english_multichoice_4
    elif science_type == SCIENCE_DOUBLE:
        quiz = double_science_quiz
        multichoice_1 = double_science_multichoice_1
        multichoice_2 = double_science_multichoice_2
        multichoice_3 = double_science_multichoice_3
        multichoice_4 = double_science_multichoice_4
    elif science_type == SCIENCE_GENERAL:
        quiz = general_science_quiz
        multichoice_1 = general_science_multichoice_1
        multichoice_2 = general_science_multichoice_2
        multichoice_3 = general_science_multichoice_3
        multichoice_4 = general_science_multichoice_4
    elif maths_type == MATH_11MA1:
        quiz = ma1_quiz
    elif maths_type == MATH_11MA2:
        quiz = ma2_quiz

    # Giving questions and storing data (non-multichoice quizzes)
    if subject == OPTION_MATH:
        for questions in quiz:
            while answering:
                try:
                    answer = int(input(questions))
                except ValueError:
                    print("PLEASE ENTER AN INTEGER")
                    continue
                except IndexError:
                    print("PLEASE ENTER AN INTEGER")
                    continue
                if answer == int(quiz[questions]):
                    print("CORRECT!!!")
                    score += 1
                    break
                else:
                    print("WRONG")
                    break      



    # Giving questions and storing data (multichoice quizzes)
    elif subject == OPTION_ENGLISH or subject == OPTION_SCIENCE:
        for questions in quiz:
            while answering:
                print(questions)
                print(multichoice_1[i])
                print(multichoice_2[i])
                print(multichoice_3[i])
                print(multichoice_4[i])
                try:
                    answer = int(input(""))
                except ValueError:
                    print("PLEASE ENTER A NUMBER FROM 1 TO 4")
                    continue
                except IndexError:
                    print("PLEASE ENTER A NUMBER FROM 1 TO 4")
                    continue

                if answer == int(quiz[questions]):
                    print("CORRECT!!!")
                    score += 1
                    i += 1
                    break
                elif answer > MULTICHOICE_OPTION_HIGHEST or answer < MULTICHOICE_OPTION_LOWEST:
                    print("PLEASE ENTER EITHER 1, 2, 3 OR 4")
                    continue
                else:
                    print("WRONG")
                    i += 1
                    break

    # Finding percentage score and outputting it for user info
    print("YOU SCORED", TEN * score,"%")
            
    if score >= EXCELLENCE_SCORE:
        print("YOU ARE AT AN EXCELLENCE LEVEL")
    elif score >= MERIT_SCORE:
        print("YOU ARE AT A MERIT LEVEL")
    elif score >= ACHIEVED_SCORE:
        print("YOU ARE AT AN ACHIEVED LEVEL")
    else:
        print("LOCK IN, YOU ARE AT A NOT ACHIEVED LEVEL")

    # Asking to play again or exit to be more effiecient to user
    while restart_or_exit:   
        try:
            play_again = int(input("WOULD YOU LIKE TO COMPLETE ANOTHER QUIZ?\n1. YES\n2. NO\n"))
        except ValueError:
            print("PLEASE ENTER EITHER 1 OR 2")
            continue
        except IndexError:
            print("PLEASE ENTER EITHER 1 OR 2")
            continue

        if play_again == PLAY_AGAIN_NO:
            print("THANKS FOR VISITING" )
            quit()
        elif play_again == PLAY_AGAIN_YES:
            break
        else:
            print("PLEASE ENTER EITHER 1 OR 2")
            continue
        
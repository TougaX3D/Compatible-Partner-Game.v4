#a code i made to test my knowledge on OOP

import random

class Player:
    def __init__(self, scc = False, mental_health=100, money=600):
        self.mental_health = mental_health
        self.money = money
        self.scc = scc


class Gamelogger:
    def __init__(self, file_name="game_logs.txt"):
        self.file_name = file_name

    def Log(self,message):
        try:
            with open(self.file_name, "a", encoding="utf-8") as file:
                file.write(message + "\n")
        except Exception as e:
            print(f"Could not save log: {e}")

    def Read_logs(self):
        try:
            with open(self.file_name, "r", encoding="utf-8") as file:
                print("\n--- PAST GAME LOGS ---")
                print(file.read())
        except FileNotFoundError:
            print("\nNo saved games yet! Play a round first.\n")

class Candidate:
    def __init__(self, name, age, vibe, pros, cons, affection):
        self.name = name
        self.first_name = name.split()[0]
        self.age = age
        self.vibe = vibe
        self.pros = pros
        self.cons = cons
        self.affection = affection

    def __str__(self):
        return(

            f"Name: {self.name}\n"
            f"Age: {self.age}\n"
            f"Vibe: {self.vibe}\n"
            f"Pros: {', '.join(self.pros)}\n"
            f"Cons: {', '.join(self.cons)}\n"
            f"Starting Affection: {self.affection}/100\n"

        )
    
    def grind_hoop(self,player):
        player.money += 150
        player.mental_health = min(100, player.mental_health + 50)
        self.affection -= 5
        print("Locked in on coding and hoops. Mental health recovered!")
    

class ChillGirl(Candidate):
    def __init__(self, name, age, vibe, pros, cons, ghost_chance=20):
        super().__init__(name, age, vibe, pros, cons, affection=50)
        self.ghost_chance = ghost_chance

    def hang_out(self,player):
        player.money += 150
        if random.randint(1, 100) <= self.ghost_chance:
            print(f"{self.first_name} ghosted your message asking her to hangout. Mental -50!")
            player.mental_health -= 50
        else:
            print(f"{self.first_name} took 2 hours to reply to every text. Mental -30!")
            self.affection += 8
            player.mental_health -= 30

    def take_out(self, player):
        if random.randint(1, 100) <= self.ghost_chance:
            print(f"{self.first_name} ghosted your message asking her out on a date. Mental -50!")
            player.mental_health -= 50
        else:
            print(f"You and {self.first_name} grabbed street food and sat on a curb sharing earphones for a late-night soundtrip. Affection +15!")
            player.money -= 300
            self.affection += 15


class AcademicGirl(Candidate):
    def __init__(self, name, age, vibe, pros, cons, study_chance=15):
        super().__init__(name, age, vibe, pros, cons, affection=50)
        self.study_chance = study_chance

    def hang_out(self,player):
        player.money += 150
        if random.randint(1, 100) <= self.study_chance:
            print(f"{self.first_name} told you she was busy with school work. Mental -20!")
            player.mental_health -= 20
        else:
            print(f"Chill study call with {self.first_name}. Affection +8, Mental -5.")
            self.affection += 8
            player.mental_health -= 5

    def take_out(self, player):
        if random.randint(1, 100) <= self.study_chance:
            print(f"{self.first_name} told you she was busy with school work. Mental -20!")
            player.mental_health -= 20
        else:
            print(f"You and {self.first_name} spent hours browsing the manga and tech aisles at Fully Booked, geeking out over your favorite series. Affection +15!")
            player.money -= 300
            self.affection += 15
        


class StreetsGirl(Candidate):
    def __init__(self, name, age, vibe, pros, cons, caught_chance=30):
        super().__init__(name, age, vibe, pros, cons, affection=50)
        self.caught_chance = caught_chance

    def hang_out(self,player):
        player.money += 150
        if random.randint(1, 100) <= self.caught_chance:
            print(f"One of {self.first_name}'s other guys caught you two on your hangout and started a brawl!")
            player.scc = True
        else:
            print(f"{self.first_name}  made you feel like the only guy in the room, except she kept tilting her phone screen away from you every 5 minutes. Affection +8, Mental -35!")
            self.affection += 8
            player.mental_health -= 35

    def take_out(self, player):
        player.money -= 300
        if random.randint(1, 100) <= self.caught_chance:
            print(f"One of {self.first_name}'s other guys caught you two on your date and started a brawl!")
            player.scc = True
        else:
            print(f"Walked around Tomas Morato late at night with {self.first_name}, she was super clingy and smooth, even while dodging who kept blowing up her phone. Affection +10!")
            self.affection += 10

logger = Gamelogger()

while True:
    print("---------------------------------------------------")
    print(" Goodday! This is the Compatible Partner Game!!!")
    print("---------------------------------------------------\n")
    print("In this game you find which girl is most compatible with you, and you pick them to be your partner!!!")
    ans = input("Do you wanna play the game? (Y/N) or view logs (L): ").upper()

    if ans == "L":
        logger.Read_logs()
        continue

    if ans == "Y":
        player = Player()

        candidate1 = ChillGirl(
            name="Candice Dal Awanoras",
            age=16,
            vibe="chill",
            pros=["pretty", "matching music tastes", "no baggage"],
            cons=["replies late", "low eq"]
        )

        candidate2 = AcademicGirl(
            name="Hali Maw Magaral",
            age=17,
            vibe="passionate",
            pros=["cute", "academic achiever", "nerdy", "high eq & iq"],
            cons=["focused on acads"]
        )

        candidate3 = StreetsGirl(
            name="Shea S Notakiper",
            age=19,
            vibe="attention - seeking",
            pros=["sexy", "beautiful", "clingy", "high eq"],
            cons=["in multiple relationships", "emotional instability"]
        )

        print("\n--- Candidate 1 ---")
        print(candidate1)

        print("--- Candidate 2 ---")
        print(candidate2)

        print("--- Candidate 3 ---")
        print(candidate3)

        while True:
            ans2 = input("Please enter which candidate to choose as your partner!!! (1/2/3): ")
            if ans2 == "1":
                chosen_girl = candidate1
                break
            elif ans2 == "2":
                chosen_girl = candidate2
                break
            elif ans2 == "3":
                chosen_girl = candidate3
                break
            else:
                print("\nYou did not input correctly! Please choose between (1/2/3)\n")

        print("\n------------------------------------------------------------")
        print(f"You locked in {chosen_girl.first_name}! Let's see how the next 5 days go...")
        print("------------------------------------------------------------")
        logger.Log("------------------------------------------")
        logger.Log(f"    New Game: Locked in {chosen_girl.name}")
        logger.Log("------------------------------------------\n")

        for day in range(1, 6):
            print(f"\n--- Day {day} | Money: ₱{player.money} | Mental: {player.mental_health}% | Affection: {chosen_girl.affection}/100 ---")
            print("1. Take her out (-₱300) | 2. Text / Hang out (Free) | 3. Grind / Hoop (+Mental)")
            move = input("Choice (1/2/3): ")

            if move == "1" and player.money >= 300:
                chosen_girl.take_out(player)
            elif move == "2":
                chosen_girl.hang_out(player)
            elif move == "3":
                chosen_girl.grind_hoop(player)
            else:
                print("Invalid move or not enough cash! Day wasted.")

            if player.scc == True:
                print("\n------------------------------------------------------------------------------------------------------------------------------------")
                print(f"DODGED A BULLET ENDING: You survived the brawl, realized {chosen_girl.first_name} wasn't worth the chaos, and walked away with your self-respect intact.")
                print("------------------------------------------------------------------------------------------------------------------------------------")               
                logger.Log("\n --- Result: DODGED A BULLET ENDING ---")
                break

            logger.Log(f"--- Day {day} | Choice: {move} | Money: ₱{player.money} | Mental: {player.mental_health}% | Affection: {chosen_girl.affection}/100 ---")

            if player.mental_health <= 0:
                print("\n--------------------------------------------------------------------------")
                print("    BURNOUT ENDING: Your mental health hit 0. You took a break from dating.")
                print("---------------------------------------------------------------------------")
                logger.Log("\n --- Result: BURNOUT ENDING ---")
                break
        else:
            if chosen_girl.affection >= 80:
                print("\n-----------------------------------")
                print(f"   YOU WON! Locked in with {chosen_girl.first_name}!")
                print("-----------------------------------")
                logger.Log(f"\n --- Result:WON with {chosen_girl.first_name} ---") 
            else:
                print("\n-------------------------------------------------------------")
                print(f"     FRIENDZONED ENDING: {chosen_girl.first_name} said 'let's just be friends.'")
                print("-------------------------------------------------------------")
                logger.Log("\n--- Result: FRIENDZONED ENDING ---")

        print("\n--------------------Final stats--------------------")
        print(f"    Money: ₱{player.money} | Mental: {player.mental_health}% | Affection: {chosen_girl.affection}/100    ")
        print("---------------------------------------------------")

        logger.Log("\n--------------------Final stats--------------------")
        logger.Log(f"  Money: ₱{player.money} | Mental: {player.mental_health}% | Affection: {chosen_girl.affection}/100    ")
        logger.Log("---------------------------------------------------")


        again = input("\nPlay again? (Y/N): ").upper()
        if again != "Y":
            print("Thanks for playing!")
            break
    else:
        print("Maybe next time!")
        break


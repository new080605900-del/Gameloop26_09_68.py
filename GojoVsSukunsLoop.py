"""
Gojo Vs Suluna
โดยที่เราจะเล่นเป็น Suluna ท่าโจมตี 2 ท่าคือท่าตีปกติแลกางนาเขต
และ Gojo จะเป็น Bot โดยสุ่มท่าโจมตี 2 ท่าเช่่นกันท่าโจมตีปกติและ Murasaki 
Malevolent shrine และ Murasaki จะต้องใช้ mana ในการโจมตี ชึ้งจะได้จากการโจมตีแต่ละ Turn
"""
import random #ประการ Syntex ให้มีการสุ่มค่าได้

gojo_hp = 79841 #เลือดของตัวละคร
sukuna_hp = 59499
sukuna_mana = 0 #ค่า mana เริ่มต้นของแต่ละตัวละคร
gojo_mana = 0
print("-------------------------------------------------------- Character Status ----------------------------------------------") #ประกาศค่าพื้นฐานให้ผู็เล่นรู้ เลื่อด,พลังโจมตี,ท่าโจมตี
print("GoJo Status\nHP : 158,809\nATK : 1209\nPassiveskill : Mugen\nMana : 7\nSpecial Attack : Murusaki") 
print("Sukuna Status\nHP : 90,741\nATK : 1509\nPassiveskill : Kingforcurse\nMana : 5\nSpecial Attack : Malevolent Shrine")
print("--------------------------------------------------------- Let start ----------------------------------------------------")

def sukuna_normal_attack(l):                                                                                   #ฟั่งชั่นสำหรับการโจมตีปกติของsukuna
    global gojo_hp                                        # global คือการของใช้ค่าตัวแปรด้านนอก ฟั่งชั่น
    sukuna_1 = random.randint(1498,2389)
    gojo_hp = gojo_hp - (sukuna_1 + ((sukuna_1 * 20) / 100))
    return gojo_hp
def sukuna_skill_attack(l):                                                                                    #ฟั่งชันท่าโจมตีพิเคษของ Sukuna
    global gojo_hp
    sukuna_2 = random.randint(16904,25953)
    gojo_hp = gojo_hp -(sukuna_2 + ((sukuna_2 * 20) / 100))
    return gojo_hp
def gojo_normal_attack(l):                                                                                     #ฟั่งชั่นสำหรับการโจมตีปกติของgojo
    global sukuna_hp
    gojo_1 = random.randint(1193,1389)
    sukuna_hp = sukuna_hp - (gojo_1 + ((gojo_1 * 45) / 100))
    return sukuna_hp
def gojo_skill_attack(l):                                                                                      #ฟั่งชันท่าโจมตีพิเคษของ Gojo
    global sukuna_hp
    gojo_2 = random.randint(190413,20987)
    sukuna_hp = sukuna_hp - (gojo_2 + ((gojo_2 * 45) / 100))
    return sukuna_hp


while True:                                                                                                     # ถ้า เป็นจริง
    gojogot = input("****Enter tpye attack For sukuna****\nBasic attack enter 'b'\nMalevolrnt Shrine (use 5 mana)'x'\nEnter here : ") #รับค่า input เป็นท่่าโจมตี B คือโจมตีปกติ และ X คือท่าพิเคษ
    if gojogot.lower() == "b":                                                                                   #ถ้า input เป็น b ให้ทำ
        gojo_hp_1 = sukuna_normal_attack(gojogot)
        print(f"Gojo hp now is {gojo_hp_1}")
        sukuna_mana +=1
        print(f"sukuna mana is {sukuna_mana}")
        
        sukunagot = random.randint(0,100)                                                                        #ถ้า player โจมตี b (โจมตีปกติ)เสร็จแล้ว ให้สุ่ม ว่าgojoจะใช้ท่าอะไรโจมตี 
        if sukunagot <=79:                                                                                       # 80% ที่gojo (Bot) จะโจมตีปกติ
            print("Gojo(BOT) use normal attack")
            sukuna_hp_1 = gojo_normal_attack(sukunagot)
            print(f"sukuna hp now is {sukuna_hp_1}")
            gojo_mana+=1
            print(f"gojom mana is {gojo_mana}") 
        elif sukunagot >=80:                                                                                      # 20%ที่ gojo(Bot) จะโจมตีพิเคษ
            if gojo_mana >= 7:                                                                                    # ถ้า mana Gojo  มีมากกว่า 5 หน่วยจะสามารถใช่ท่า Murasaki ได้                 
                print("Gojo(BOT) use Murasaki!!!!")
                sukuna_hp_2 = gojo_skill_attack(sukunagot)
                print(f"sukuna hp nom is {sukuna_hp_2}")
                gojo_mana -=7
        else:
            print("Gojo not attack this turn")                                                                     # ถ้า mana gojo มีค่าไม่ถึง 7 หน่วยจะไม่โจมตี
        
    elif gojogot.lower() == "x":                                                                                   # ถ่้า input เป็น x ให้ทำ
        if sukuna_mana >= 5:                                                                                       # ถ้า sukuna mana มากกว่า 5 ให้ทำตาม fuction
            gojo_hp_2 = sukuna_skill_attack(gojogot)
            print(f"Gojo hp nom is {gojo_hp_2}")
            sukuna_mana -=5
        else :
            print("Cannot attack mana need morethan 5 ")                                                           # ถ้ามานาไม่ใช่ มากกว่า 5 ให้ทำ
            
            sukunagot = random.randint(0,100)
        if sukunagot <=79:
            print("Gojo(BOT) use normal attack")
            sukuna_hp_1 = gojo_normal_attack(sukunagot)
            print(f"sukuna hp now is {sukuna_hp_1}")
            gojo_mana+=1
            print(f"gojom mana is {gojo_mana}")
        elif sukunagot >=80:
            if gojo_mana >= 7:
                print("Gojo(BOT) use Murasaki!!!!")
                sukuna_hp_2 = gojo_skill_attack(sukunagot)
                print(f"sukuna hp nom is {sukuna_hp_2}")
                gojo_mana -=7
        else:
            print("Gojo not attack this turn")                                                                      # ถ้า mana ไช่ 7 หรือมากกส่า ให้ทำ


    else:

        print("input need only 'b' and 'x' plese try again")

    
    print("-------------------------------------------------------------------Next turn--------------------------------------------------")
    
    if gojo_hp <= 0:
        print("Gojo lose")                                                                                              # ถ้าเลือดใครน้อยกว่า 0 ให้ คนนั้น แพ้
        break
    elif sukuna_hp <=0:
        print("Sukuna lose")
    


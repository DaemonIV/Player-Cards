import requests
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
import os
import random
import time

#========================= GETTING INFO FROM TXT FILE ==========================



with open("config.txt", "r", encoding="utf-8") as config:
    lines = [line.strip("[]\r\n") for line in config.readlines()]

pose = lines[0]
user_input_font = lines[1]
user_input_colour = lines[2]
user_input_font_size = lines[3]
numbered = lines[4]
opened = lines[5]



player_list = open("player_list.txt", "r")

player_names = [name.strip("[]\r\n") for name in player_list.readlines()]

print(player_names)

player_list.close()


def generate_player_card(user_input_username, user_input_font, user_input_colour, user_input_font_size, pose, background, num):

    if pose == "random":
        poses = ['default', 'marching', 'walking', 'crouching', 'crossed', 'criss_cross', 'ultimate', 'isometric', 'head', 'cheering', 'relaxing', 'trudging', 'cowering', 'pointing', 'lunging', 'dungeons', 'facepalm', 'sleeping', 'dead', 'archer', 'kicking', 'mojavatar', 'reading', 'high_ground', 'clown', 'bitzel', 'pixel', 'profile']
        pose = random.choice(poses)
        print(f"Random pose selected: {pose}")
    img = Image.open('blank.png')
    draw = ImageDraw.Draw(img)
    


    #========================= GETTING PLAYER SKIN ==========================

    url = f"https://starlight.lunareclipse.studio/api/v1/render/{pose}/{user_input_username}/full"
    response = requests.get(url)
    if response.status_code == 200:
        with open("player_skin.png", "wb") as f:
            f.write(response.content)
            print("Player skin downloaded successfully.")
    elif response.status_code == 429:
        print("Rate limit exceeded. Waiting for 5 seconds before retrying...")
        error_message = open("error.txt", "w")
        error_message.write(f"Rate limit exceeded while fetching player skin for username: {user_input_username}. Pose: {pose}\n")
        error_message.write(f"URL: {url}\n")
        error_message.close()
        
        while response.status_code == 429:
            time.sleep(5)  
            response = requests.get(url)
            if response.status_code == 200:
                    with open("player_skin.png", "wb") as f:
                        f.write(response.content)
                        print("Player skin downloaded successfully.")
        

    else:
        print(f"Failed to download player skin. Status code: {response.status_code}")
        print(url)
        error_message = open("error.txt", "w")
        error_message.write(f"Failed to fetch player skin for username: {user_input_username}. Status code: {response.status_code}. Pose: {pose}\n")
        error_message.write(f"URL: {url}\n")
        error_message.close()

    



    while len(user_input_colour) != 6 or not all(c in '0123456789ABCDEFabcdef' for c in user_input_colour):
        user_input_colour = input("Enter the hex colour you wish for the text (e.g. FF0000): ")
        if user_input_colour.startswith('#'):
            user_input_colour = user_input_colour[1:]
        if len(user_input_colour) != 6 or not all(c in '0123456789ABCDEFabcdef' for c in user_input_colour):
            print("Invalid input. Please enter a valid hex colour code.")

    R_value = int(user_input_colour[0:2], 16)
    G_value = int(user_input_colour[2:4], 16)
    B_value = int(user_input_colour[4:6], 16)


    #========================= ADDING PLAYER SKIN ==========================
    img = Image.open("blank.png").convert("RGBA")

    skin = Image.open("player_skin.png")

    x = int((img.width - skin.width) / 2)
    y = int((1080 - skin.height) / 2)
    y = y + 15

    x0 = x - 10
    y0 = y - 10
    x1 = x + skin.width + 10
    y1 = y + skin.height + 10

    IMG_Name_Rec = ImageDraw.Draw(img)
    IMG_Name_Rec.rounded_rectangle([(x0, y0), (x1, y1)], radius=15, fill=(0, 0, 0, 100), outline=None, width=1, corners=None)

    img.paste(skin, (x, y), skin)


    #========================= ADDING PLAYER NAME ==========================   
    font = ImageFont.truetype(user_input_font, int(user_input_font_size))
    text_length = draw.textlength(user_input_username, font=font)
    x = ((img.width - text_length) / 2) - 5
    y = img.height / 1.1 - user_input_font_size / 2

    x0 = x - 10
    y0 = y - 2
    x1 = x + text_length + 5
    y1 = y + user_input_font_size + 2

    IMG_Name_Rec = ImageDraw.Draw(img)
    IMG_Name_Rec.rounded_rectangle([(x0, y0), (x1, y1)], radius=15, fill=(0, 0, 0, 100), outline=None, width=1, corners=None)

    IMG_username = ImageDraw.Draw(img)
    IMG_username.text((x, y), user_input_username, fill=(R_value, G_value, B_value, 255), font=font)

    if numbered == "True":
       text_length = draw.textlength(str(num), font=font)
       x = 10
       y = 10
       x0 = x
       y0 = y
       x1 = text_length + 10
       y1 = user_input_font_size + 5
       IMG_Num_Rec = ImageDraw.Draw(img) 
       IMG_Num_Rec.rounded_rectangle([(x0, y0), (x1, y1)], radius=15, fill=(0, 0, 0, 100), outline=None, width=1, corners=None)

       IMG_Num = ImageDraw.Draw(img)
       IMG_Num.text(((x + 5), y), str(num), fill=(R_value, G_value, B_value, 255), font=font)

    
    img.save("stats.png")

    #========================= FINAL IMAGE ==========================


    

    
    

    background = Image.open("background.png")

    overlay = Image.open("stats.png")

    background.paste(overlay, (0, 0), overlay)

    folder = "result"
    os.makedirs("result", exist_ok=True)
    file_path = os.path.join("result", f"{num} {user_input_username}.png")

        
    background.save(file_path)
    if opened == "True":
        
        background.show()


        
for num, name in enumerate(player_names, start=1):
    generate_player_card(name, user_input_font, user_input_colour, int(user_input_font_size), pose, "background.png", num)
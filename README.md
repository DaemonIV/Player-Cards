Free Minecraft player card generator! This tool is perfect for hosts making solo events such as a life series remake. Very simple to use, required python. 
The tutorial is on Windows 11, so if you are on mac or linux, you are on your own on downloading python. The program itself should work.
Watch this video here for a tutorial, otherwise read below:

Youtube video tutorial: https://youtu.be/_TeqGOoS2Fc

DOWNLOADING PYTHON

First go to python.org/downloads or the microsoft store and download the latest Python 3 release. This was made in Python 3.11 but anything after that should work too.
After downloading python, you can test if it works by going into your terminal (type CMD in your windows searchbar) and type the command: python --version

After downloading python, you will need to download the necessary libraries.
Go back into your terminal (type CMD in your windows searchbar) and type this command: pip install requests Pillow


SETTING UP THE FOLDER AND RUNNING

You will need to download the zip by pressing the code button and then .zip on the top of the github repo.
After extracting the file, you will open the folder and find a bunch of files. 
In the config.txt, there are 6 variables you can change, all with explanation in the config_example.txt
On the first line, you will have what pose the players will be in. You can chose from the following:

random, default, marching, walking, crouching, crossed, criss_cross, ultimate, isometric, head, cheering, relaxing, trudging, cowering, pointing, lunging, dungeons, facepalm, sleeping, dead, archer, kicking, mojavatar, reading, high_ground, clown, bitzel, pixel, ornament, profile

On the second line, you can chose what font you want. Simply search for a font file online that you like (such as Trashand, the official life series font) and put it in the folder and change the second line to the font file name.

On the third line you will have a choice of colour of the text. Any hexadecimal code would work, such as FF0000 for red, 00FF00 for green and 0000FF for blue.

On the fourth line, pick any number between 100 and 255 for your font size

On the fifth is whether you want the player cards to be numbered in the top left

On the sixth is whether you want each file to open automatically



After setting up the config.txt to your liking, open player_list.txt. In here, put all the names of the players you want. In there, there are already 2 usernames. They do not need to be case sensitive to work, however it will effect the result.

You may change the background to whatever you want, just rename it to background.png. Any images that aren't 1920*1080 may break.

Once everything is completed, it'll be in the results folder. If any skins are incorrect, check the error.txt to see whether the API is down or if the username you typed is incorrect.

Enjoy <3

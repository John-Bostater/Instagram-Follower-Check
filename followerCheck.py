'''
[Author]: John Bostater

[Creation Date]: 12/7/26

[Description]:
	Allow users to check various statistics gathered from their Instagram/Meta's Profile Data Request (.JSON)

'''


#Imports
#-----------------------
import json
import subprocess
from pathlib import Path
#-----------------------



#[Variables]
#-----------------------------------------------------------------------------------------------------------------------------------------

#List of Followers
followersList = []

#List of Following
followingList = []


#UI String
uiString = '''

Instagram Follower Check
--------------------------------------------------
0: See all Current Followers
1: See all Current Following
2: See who you follow that doesn't follow you back
3: See who follows you that you don't follow back
\033[31m4: Exit\033[0m
--------------------------------------------------

What would you like to do? [0-4]: '''

#-----------------------------------------------------------


#[Function(s)]
#-----------------------------------------------------------

#Clear the terminal
def ClearTerminal(): subprocess.run("cls", shell=True)

#-----------------------------------------------------------


#[Populate Data]
#--------------------------------------------------------------------------------

#[Collect Following]
with open(Path('user-data', 'following.json'), 'r') as followingJson:
			
	#Parse over all persons in the  .json and print their usernames
	for parsedFollowing in json.load(followingJson)["relationships_following"]:

		#Name of the user you are following
		followingList.append(parsedFollowing["title"])

#Organize Alphabetically
followingList.sort(key=str.lower)			


#[Collect Followers]
with open(Path('user-data', 'followers.json'), 'r') as followerJsonData:
			
	#Parse over all persons in the  .json and print their usernames
	for parsedFollower in json.load(followerJsonData):

		#Load the JSON data
		followersList.append(parsedFollower["string_list_data"][0]["value"])

#Organize Alphabetically
followersList.sort(key=str.lower)			

#--------------------------------------------------------------------------------


#[Program Loop]
#---------------------------------------------------------------------

#Infinite While loop to keep reprompting the user
while True:

	#Variable to hold the user's choice
	userChoice = -1


	#Prompt the user on how they would like to continue
	try: userChoice = int(input(uiString))

	#Error(s) will be handled by default/_ case
	except: pass


	#Choice Handling
	match(userChoice):

		#[Current Followers]
		case 0: 

			#Clear the user's choice
			ClearTerminal()

			#Parse over all persons in the  .json and print their usernames
			for parsedFollower in followersList: print(parsedFollower)


		#[Current Following]
		case 1: 

			#Clear the user's choice
			ClearTerminal()

			#Parse over all persons in the  .json and print their usernames
			for parsedFollowing in followingList: print(parsedFollowing)


		#[See users you follow who do NOT follow you back]
		case 2: 

			#Clear the user's choice
			ClearTerminal()

			#Statement
			print("People you follow who do NOT follow you back\n")

			#[Parse Following & Check Against Followers]
			for parsedFollowing in followingList:			

				#User DOES follow you back (name printed in green)
				if(parsedFollowing in followersList): print(f"\033[32m{parsedFollowing}\033[0m");

				#User does NOT follow you back (name printed in red)
				else: print(f"\033[31m{parsedFollowing}\033[0m");


		#[See users who follow you that you do NOT follow back]
		case 3:

			#Clear the user's choice
			ClearTerminal()

			#Statement
			print("People who follow you that you do NOT follow back\n")

			#[Parse Following & Check Against Followers]
			for parsedFollower in followersList:			

				#User DOES follow you back (name printed in green)
				if(parsedFollower in followingList): print(f"\033[32m{parsedFollower}\033[0m");

				#User does NOT follow you back (name printed in red)
				else: print(f"\033[31m{parsedFollower}\033[0m");


		#Exit the program
		case 4: 
			
			#Clear the terminal
			ClearTerminal() 
		
			#Leaving Statement
			print('\nGoodbye!\n') 

			#Break the program loop
			break


		#[Default Case]
		#	User Error, just clear the terminal as the user will be reprompted above
		case _: ClearTerminal(), print('\033[31mERROR\033[0m  Must enter a valid number [0-3]', end='')

#-----------------------------------------------------------------------------------------------------------------------------------------
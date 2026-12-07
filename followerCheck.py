'''
[Author]: John Bostater

[Creation Date]: 12/7/26

[Description]:
	Allow users to check various statistics gathered from their Instagram/Meta's Profile Data Request (.JSON)

'''


#Imports
#------------------
import os
import json
#------------------



#[Variables]
#-----------------------------------------------------------

#OS type	[Unix: False]  [Windows: True]
osType = True if os.name == 'nt' else False

#UI String
uiString = '''

Instagram Follower Check
--------------------------------------------------
0: See all Current Followers
1: See all Current Following
2: See who you follow that doesn't follow you back
\033[31m2: Exit\033[0m
--------------------------------------------------

What would you like to do? [0-2]: '''

#-----------------------------------------------------------



#Program Loop
#---------------------------------------------------------------------

#Prompt the user on how they would like to proceed



#---------------------------------------------------------------------

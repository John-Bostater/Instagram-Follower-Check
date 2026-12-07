# **Instagram Follower Check**
**[Compatible with]:** Windows, Mac, Linux <br>

Data processing for a user's Followers & Following, created this since some information is not easily accessible from instagram & is just easier to automate or see in plaintext.

[**Privacy Statement**](info/PrivacyStatement.md)

<br>


## **How to run / Usage**
You first must adhere to the following folder structure as shown below to get the program to run. 

<img src="./images/DirectoryExample.png" alt="Description">


<br>

**Contents of the Directory &nbsp; user-data**<br>

	user-data/
	├── followers.json
	└── following.json

**Note:** &nbsp; *The naming of the Parent Directory does **NOT** matter for this to run, could be: Downloads, Documents, Desktop, etc. anything works!* <br>

<br>


**Important** <br>

`You will have to gather followers.json and following.json by following the steps described in the Instructions link below`

[**Click here to Access the Instructions**](info/gatheringUserData.md)

<br>


Once you comply with the folder structure, simply execute the script with a python compiler as such:

	python followerCheck.py


<br>


## ***Notes***

### Choice #2 data:
	Green = User IS following you back

	Red = User is NOT following you back
<br>

### Choice #3 data:
	Green = You ARE following the user back

	Red = You are NOT following the user back

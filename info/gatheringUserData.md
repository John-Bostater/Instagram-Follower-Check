## **Instructions for gathering your followers & following list as a JSON**


- Open &nbsp; `Instagram`

- Click on your &nbsp; `Profile / Profile Picture` &nbsp; so it is within view (bottom-right most icon on mobile)

- Click the &nbsp; `Three Vertically aligned Horizontal Lines` &nbsp; on the top right of the view

- Click &nbsp; `Meta Account` &nbsp; 

- Go to &nbsp; `Your information and permissions` &nbsp; 

- Then go to &nbsp; `Export your information` &nbsp; 

- Press &nbsp; `Create Export` &nbsp; 

- Select &nbsp; `Export to device` 


<br>

**! THE IMPORTANT STEPS !**

- Under &nbsp; `Format` &nbsp; Select &nbsp; **JSON** 

- Under &nbsp; `Date range` &nbsp; Select &nbsp; **All time**

- **(Optional)**: &nbsp; Follow the &nbsp; `! RECOMMENDED STEPS !` &nbsp; below before proceeding

- Once that's all done click &nbsp; `StartExport` &nbsp; & wait for a confirmation email from Meta to download your .zip

- Once you have downloaded your .zip file, unzip it, open the unzipped file, go to &nbsp; **connections** &nbsp; then &nbsp; **followers_and_following**

- There you will find  &nbsp; **followers.json** (might be named: followers_1.json) &nbsp; & &nbsp; **following.json**

- Create a directory next to your python script called &nbsp; `user-data` &nbsp; if you have not already

- Copy & Paste the two files into &nbsp; `user data` &nbsp;ALSO MAKE SURE to rename &nbsp; `followers_1.json` &nbsp; to &nbsp; `followers.json` &nbsp; too! &nbsp; (if it was named as such, of course)


- Run the script via the command line with the following command:

		python followerCheck.py

<br>


**! RECOMMENDED STEPS !**

- Under &nbsp; `Customize information` &nbsp; Select &nbsp; **Clear all** &nbsp; for all fields and only leave the checkbox for &nbsp;  `Followers & following` &nbsp; marked &nbsp; (unless you want ALL of your data, lol)

- Under &nbsp; `Quality` &nbsp; Select &nbsp; **Lower quality** &nbsp;
	(doesn't do anything because we don't export images, just makes the request process a little faster) 
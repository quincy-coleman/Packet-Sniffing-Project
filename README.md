Final Project 4770 - Quincy Coleman

This project presented the opportunity to fine tune the skills taught in previous lessons. More notably the ability to sniff packets from your network. With this project I tried to use an interface that I was not too familiar with but similar to what we had been using in class. The notepad and the command prompt and it turned out to go pretty successful, I also picked up a couple of new skills in regard to this. 
I decided for ease of use and to help with code editing to create different files that could all be ran in a sequence to allow my code to work and also for it to be easier to explain here. The folder for my files is Final Project 4770 and the sub files within it are as follows: sniff.py, dashb.py, log.py, run.py, and packets.db. I will speak about these individually and then describe how they all work together for the final product of my project.

 Set-up:
sniff.py is my sniffer file this is the file that captures network packets using scapy and logs the data associated with each packet. This script creates a table to hold metadata for the traffic that is captured throughout a network. Using the sniff function out of scapys library this script monitors the traffic coming across the network filtering ip packets along the way. It logs processed packets to be stored for view at anytime and has a function that closes the database when exiting the script.

dash.py is the script that helps give a better visuals and sorts out the rather messy data in the packets.db file allowing it to have a more user friendly view. This dashb.py file allows a view of a graph as well as 2 tables that show a variety of things. The graph covers how the packets are categorized by protocol, if only one type of traffic is coming through that is the only graph that will pop up but if there is multiple types of traffic you will see multiple graphs. There is also a metadata table that breaks down each type of traffic being logged up to 30 and displays what exactly is going on with that particular part of traffic. This dash script refreshes every 20 second which offers a real time look at the network traffic. There is also another table which shows the top ip's and the amount of packets that have traveled across the network due to that particular ip. Dash is great for viewing network traffic and noticing specific trends.

log.py logs the networks packets showing details about each one within the database. This is what dash.py pulls from to put data on display. Log is essential the writer of the data. It fetches the latest packets and it also keeps track of the top ip addressed by counting the packets to high traffic areas.

run.py takes all of the scripts previously mentioned and compiles them to be ran without having to open more than one terminal.

packets.db is the database that all the information is pulled from, looking inside the file is quite confusing and that is why the user interface makes the information digestible for a typical user.

Challenges:

I did experience two challenges while creating this project. The first one I ran into was in relation to the dashboard, it took a while for me to figure out how to understand how to get the graph working and I do believe that the user would have a hard time understanding it if it was not explained. I tried to get labels for the x-axis which shows the network protocols being used and the y axis which shows the number of packets using a specific protocol but I could not figure out how to get words to show up around it. It is worth mentioning that I did have to get quite a bit of help from GitHub and gpt for jargon and setup to get things to show up the way they do.

My second problem was more so self afflicted. I attempted to figure out a way to reset the database whenever the scripts were closed to allow for a more accurate real time observation. When you run the scripts it picks up where it has left off and shows data that may be dated. I wanted to figure out a way to clear it but realized that it was not possible in the instance of a live dashboard. From what I gathered through research this is not possible while using a live database since the sniff.py uses a global database and does not close until the script ends there is not a way for it to also execute the clearing procedure that I was trying to implement. If I had more time I may have found a workaround but then I also realized that would defeat the purpose of the database because you would not be able to see the old data accumulated in the database.

Key Feature:

The key feature that I enjoyed the most was creating a table of the 30 most recent packets this shows the details of traffic coming through including the time the packet was captured, where thepacket was headed and the type of protocol being used. This list updates every 20 seconds too allowing visualization of packets as they are being used.

Another key feature is the ability to run all the components together, this was my favorite key feature to find as it helped me learn something about python I did not know before. Using the run.py function was far easier than opening a terminal and running each script individually.

